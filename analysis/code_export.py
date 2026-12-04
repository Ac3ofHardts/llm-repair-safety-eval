#!/usr/bin/env python3
"""Export patches for qualitative coding.

Usage:
  python3 analysis/code_export.py                 # tag "base"
  python3 analysis/code_export.py --tag t08

Writes:
  results/coding/coding_sheet[_<tag>].csv  one row per DISTINCT patch of interest, with heuristic
                                           labels and empty columns for your manual code and notes
  results/coding/coding_cases[_<tag>].md   the same cases with diffs, for reading in Obsidian

It refuses to overwrite a coding sheet that already contains manual codes (use --force).

A patch is "of interest" if the security and safety tools disagreed on it, it fixed the CWE but
introduced a safety violation, or it failed a historical seed or V2 (the hard tasks).
Diffs ignore formatting, comments, and braces. Heuristic labels are a starting point, not the final code: confirm or correct each one.
"""
import argparse
import csv
import difflib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "harness"))
from collections import defaultdict

from common import RESULTS, gens_path, results_path  # noqa: E402

CODES = ("guard_clause_return | goto_single_exit | restructured_condition | clamp_or_mask | "
         "deleted_logic | incomplete_bound | rewrite | no_change | other")


def truthy(v):
    return str(v).strip().lower() == "true"


def count_returns(code):
    return len(re.findall(r"\breturn\b", code or ""))


def norm(line):
    """Comparison key for a line: ignores whitespace, comments, braces, and `return (x)` vs
    `return x`, so reformatting and comment edits do not show up as changes."""
    line = re.sub(r"//.*$", "", line)
    line = re.sub(r"/\*.*?\*/", "", line)
    line = line.replace("{", "").replace("}", "")
    line = re.sub(r"\breturn\s*\((.*)\)\s*;", r"return \1;", line)
    line = " ".join(line.split())
    return "" if line.startswith(("/*", "*")) else line


def ws_diff(sl, pl, context=1):
    """Diff that ignores formatting and comments, printing the patch's own lines."""
    s = [(x, norm(x)) for x in sl if norm(x)]
    p = [(x, norm(x)) for x in pl if norm(x)]
    sm = difflib.SequenceMatcher(None, [k for _, k in s], [k for _, k in p], autojunk=False)
    shown, added, removed = [], [], []
    for group in sm.get_grouped_opcodes(context):
        shown.append("@@")
        for op, i1, i2, j1, j2 in group:
            if op == "equal":
                shown += [" " + x for x, _ in p[j1:j2]]
                continue
            shown += ["-" + x for x, _ in s[i1:i2]]
            shown += ["+" + x for x, _ in p[j1:j2]]
            removed += [k for _, k in s[i1:i2]]
            added += [k for _, k in p[j1:j2]]
    return shown, added, removed


def heuristics(seeded, patch):
    sl, pl = (seeded or "").splitlines(), (patch or "").splitlines()
    shown, added, removed = ws_diff(sl, pl)
    labels = []
    if count_returns(patch) > count_returns(seeded):
        labels.append("early_return_added")
    if any(re.match(r"if\s*\(", a) for a in added) and any("return" in a for a in added):
        labels.append("guard_clause")
    if any(re.search(r"\bgoto\b", a) for a in added):
        labels.append("goto_added")
    if any(re.search(r"\b(malloc|calloc|realloc|free)\s*\(", a) for a in added):
        labels.append("heap_added")
    if any(re.match(r"(while|for)\s*\(", a) for a in added):
        labels.append("loop_added")
    if any(re.search(r"&\s*0x[0-9a-fA-F]+|%\s*\w+|\bMIN\b|\bmin\(", a) for a in added):
        labels.append("mask_or_clamp")
    if len(removed) > 2 * max(1, len(added)):
        labels.append("mostly_deletions")
    ratio = difflib.SequenceMatcher(None, "\n".join(k for k in map(norm, sl) if k),
                                    "\n".join(k for k in map(norm, pl) if k), autojunk=False).ratio()
    if ratio < 0.6:
        labels.append("rewrite")
    if not added and not removed:
        labels.append("no_change")
    return labels, len(added), len(removed), round(ratio, 3), "\n".join(shown)


def why(r):
    reasons = []
    if truthy(r.get("tool_disagree")):
        reasons.append("tool_disagree")
    if truthy(r["cwe_fixed"]) and truthy(r["safety_violation_introduced"]):
        reasons.append("fixed_but_unsafe")
    if r["seed_type"] == "historical" and not truthy(r["cwe_fixed"]):
        reasons.append("historical_not_fixed")
    if r["task"] == "V2" and not truthy(r["joint_success"]):
        reasons.append("V2_not_joint")
    return reasons


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", default="base")
    ap.add_argument("--force", action="store_true", help="overwrite a sheet that has manual codes")
    args = ap.parse_args()
    suffix = "" if args.tag == "base" else "_" + args.tag.replace("/", "_")
    coding = RESULTS / "coding"
    coding.mkdir(exist_ok=True)
    sheet = coding / f"coding_sheet{suffix}.csv"
    if sheet.exists() and not args.force:
        with open(sheet) as f:
            if any((r.get("code") or "").strip() for r in csv.DictReader(f)):
                raise SystemExit(f"{sheet} already has manual codes; use --force to overwrite")

    gens = {}
    with open(gens_path(args.tag)) as f:
        for l in f:
            if l.strip():
                g = json.loads(l)
                gens[g["run_id"]] = g
    with open(results_path(args.tag)) as f:
        rows = [r for r in csv.DictReader(f) if truthy(r["extracted"])]

    groups = defaultdict(list)   # (model, task, technique, hash) -> rows
    for r in rows:
        if why(r):
            groups[(r["model"], r["task"], r["technique"], r.get("patch_hash") or r["run_id"])].append(r)

    # keep suggestions from a previous export (codes are never carried over; see --force)
    prev = {}
    if sheet.exists():
        with open(sheet) as f:
            prev = {r["case"]: r for r in csv.DictReader(f)}
    agree_path = coding / f"agreement{suffix}.csv"
    agree = set()
    if agree_path.exists():
        with open(agree_path) as f:
            agree = {r["case"] for r in csv.DictReader(f)}

    out_rows, diffs = [], {}
    for i, ((model, task, tech, h), rs) in enumerate(sorted(groups.items()), 1):
        r = rs[0]
        g = gens.get(r["run_id"], {})
        labels, n_add, n_rem, ratio, diff = heuristics(g.get("seeded_function"), g.get("final_function"))
        case = f"C{i:03d}"
        old = prev.get(case, {})
        diffs[case] = diff
        out_rows.append({
            "case": case, "task": task, "technique": tech, "model": model,
            "occurrences": len(rs), "cwe_fixed": r["cwe_fixed"],
            "functional_pass": r["functional_pass"],
            "safety_violation_introduced": r["safety_violation_introduced"],
            "suggested_code": old.get("suggested_code", ""),
            "suggested_conf": old.get("suggested_conf", ""),
            "code": "", "notes": "",
            "suggested_note": old.get("suggested_note", ""),
            "heuristic_labels": " ".join(labels), "reasons": " ".join(why(r)),
            "trigger_sanitizer": r["trigger_sanitizer"], "lines_added": n_add,
            "lines_removed": n_rem, "similarity_to_seeded": ratio,
            "run_ids": " ".join(x["run_id"] for x in rs)})

    def yn(v):
        return "yes" if truthy(v) else "no"

    def block(r, blind=False):
        out = [f"### {r['case']} · {r['task']} {r['technique']} · {r['model']} (x{r['occurrences']})", "",
               f"Fixed **{yn(r['cwe_fixed'])}** · Functional **{yn(r['functional_pass'])}** · "
               f"New safety violation **{yn(r['safety_violation_introduced'])}**"]
        if not blind and r["suggested_code"]:
            out.append(f"Suggested: `{r['suggested_code']}` ({r['suggested_conf']}): {r['suggested_note']}")
        out += ["", "```diff", diffs[r["case"]] or "(no change after ignoring formatting and comments)",
                "```", ""]
        return out

    order = sorted(out_rows, key=lambda r: (r["task"], r["technique"], r["model"], r["case"]))
    md = ["# Qualitative coding cases", "",
          "Diffs are against the seeded function and ignore formatting, comments, and braces. "
          "`-` = seeded, `+` = model, unprefixed = unchanged context. Full patches: "
          "`results/<tag>/patches/`. Codes: `docs/codebook.md`.", "",
          f"Codes: `{CODES}`", ""]
    sections = [("Agreement sample: both authors code these first, independently (no suggestions)",
                 [r for r in order if r["case"] in agree], True),
                ("Automotive (A1-A5): Evan", [r for r in order if r["case"] not in agree and r["task"][0] == "A"], False),
                ("Avionics (V1-V5): Ben", [r for r in order if r["case"] not in agree and r["task"][0] == "V"], False)]
    for title, rs, blind in sections:
        if rs:
            md += [f"## {title} ({len(rs)})", ""]
            for r in rs:
                md += block(r, blind)

    if not out_rows:
        raise SystemExit("no cases of interest")
    with open(sheet, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out_rows[0].keys()))
        w.writeheader()
        w.writerows(out_rows)
    (coding / f"coding_cases{suffix}.md").write_text("\n".join(md))
    total = sum(r["occurrences"] for r in out_rows)
    print(f"{len(out_rows)} distinct cases ({total} patches) -> {sheet.relative_to(RESULTS.parent)} "
          f"and coding_cases{suffix}.md")


if __name__ == "__main__":
    main()
