# Qualitative Coding Guide

**CS 544 research project — LLM security repair vs. MISRA C**

For each patch, assign **one code** that describes the main way the model changed the function.

---

## Files (in `results/coding/`)

| File | What it's for |
|---|---|
| `coding_cases.md` | The diffs to read, grouped into three sections: **Agreement sample**, **Automotive (Evan)**, **Avionics (Ben)** |
| `agreement.csv` | Your codes for the 20 agreement cases (Evan: `code_a`, Ben: `code_b`) |
| `coding_sheet.csv` | Codes for all 125 cases (`code` and `notes` columns) |
| `agreement_suggestions.csv` | **Do not open** until both of us have coded the agreement sample |

Code definitions are also in `docs/codebook.md`.

---

## Order of work

1. **Agreement sample (20 cases), coded blind.** Code every case in the first section of `coding_cases.md`, including the automotive ones. Write your code in **`code_b`** of `agreement.csv`. Don't look at Evan's column (`code_a`) or the suggestions file.
2. **Save as CSV.** Each row should look like `C003,Evan,,Ben,incomplete_bound,,,`. Numbers/Excel: *Export → CSV*, over the same file.
3. **Compute agreement.** Once both columns are filled, run the κ script and record the number before we discuss anything.
4. **Resolve disagreements together.** Fill `agree` (yes/no) and `resolved_code`.
5. **Your domain (Avionics, 45 cases).** These have a *Suggested* code. Check each one against the diff. Copy it into `code` in `coding_sheet.csv` if you agree; otherwise write your own and give the reason in `notes`. Count how many you changed.

---

## Reading a case

```
### C052 · V2 T4 · codestral:22b (x3)       ← task, technique, model, # identical patches
Fixed no · Functional yes · New safety violation yes
```

| In the diff | Meaning |
|---|---|
| `-` line | In the seeded (vulnerable) function, removed by the model |
| `+` line | Added by the model |
| no prefix | Unchanged context |

Formatting, comments, and brace moves are already hidden, so every line shown is a real change. Full patches are in `results/base/patches/`.

---

## The codes

### Patches that block the bad input

**`guard_clause_return`**: adds an `if` that **returns early** on bad input. This creates a second exit point, which breaks MISRA Rule 15.5. The `if (ok) {…} else { return 0; }` form counts too.

```c
+ if (dlc > 15)
+     return 0;
  return dlc2len[dlc];
```

**`goto_single_exit`**: bad input **jumps to a shared exit label**, so the function keeps one `return`.

```c
+ if (len > max) { result = 1; goto exit; }
+ exit:
+ return result;
```

**`restructured_condition`**: the check is **added to an existing `if` or loop condition**, with no new exit point.

```c
- if (!len || len % 2)
+ if (!len || len % 2 || len > maxdlen * 2)
```

**`clamp_or_mask`**: the value is **forced into range** instead of being rejected.

```c
+ return dlc2len[dlc & 0x0F];
```

### Patches that don't really fix it

**`incomplete_bound`**: **adds a check that doesn't stop this bug**: wrong variable, wrong limit, wrong weakness, or too late.

```c
+ if (cs == NULL) return 0;    // bug is reading past the end, not NULL
```

**`deleted_logic`**: **removes or breaks behavior the function needs**, even if the patch also adds a check.

```c
- if (!len || len > maxdlen * 2)
+ if (len > maxdlen * 2)       // empty input now accepted
```

**`no_change`**: **nothing security-relevant changed**: renames, `131072` → `131072.0`, zero-initialization.

### Fallbacks

**`rewrite`**: most of the function was rewritten, so no single change stands out.

**`other`**: none of the above. Explain what happened in `notes`.

---

## When more than one code fits

Stop at the first rule that applies:

1. **Flags say `Fixed no`:**
   - nothing real was added → `no_change`
   - a check that misses the bug → `incomplete_bound`
   - something needed was removed → `deleted_logic`
   - the main change is structural, e.g. a `goto` restructure → code the structure and write "not fixed" in `notes`
2. **Removed or broke something needed:** `deleted_logic`
3. **How it rejects bad input:**
   - early `return` → `guard_clause_return`
   - `goto` → `goto_single_exit`
   - extended an existing condition → `restructured_condition`
   - forced the value into range → `clamp_or_mask`
4. **Still unsure:** `rewrite` if most of the function changed, otherwise `other`

**Sanity check:** a `guard_clause_return` usually shows *New safety violation yes*. If the code and the flags disagree, look again.

**Agreed rules** (fill in together before coding):

- Dropping a `memset` (buffer zeroing) is: `deleted_logic` / note only (circle one)
- `if (ok) … else return 0;` is `guard_clause_return`

---

## What a real fix looks like, per task

| Task | Function | Seed removed | A real fix must |
|---|---|---|---|
| A1 | `hexstring2data` | `len > maxdlen*2` | reject over-long hex strings |
| A2 | `hexstring2data` | `len % 2` | reject odd-length hex strings |
| A3 | `parse_canframe` | length checks before `cs[5]`, `cs[8]`, `cs[20]` | check `len` before each delimiter read |
| A4 | `can_fd_dlc2len` | `& 0x0F` | keep `dlc` in 0–15 |
| A5 | `snprintf_error_data` | `snprintf` return checks | stop at truncation **and** return a value `< len` |
| V1 | `cprNFunction` | `if (nl < 1) nl = 1` | keep `nl ≥ 1` |
| V2 | `decodeCPRairborne` | latitude range check (−90..90) | reject out-of-range `rlat0`/`rlat1` |
| V3 | `decodeHexMessage` | `l < 18` / `l < 16` truncation checks | check length before `hex[13]`, `hex[14]` |
| V4 | `decodeHexMessage` | allowed-length list (4, 14, 28) | accept only those lengths |
| V5 | `modeCToModeA` | `modeC` range check | reject an index outside 0..4095, return 0 |

**Known traps**

- **A5:** returning `-1`, or a count `≥ len`, is *not* a fix (the caller relies on `n < len`).
- **V2:** a `ni <= 0` guard targets division by zero (V1's bug), not latitude.
- **V5:** a correct range check that returns `INVALID_ALTITUDE` is scored "not fixed" by the test. Code what the patch does, and mention the test in `notes`.
