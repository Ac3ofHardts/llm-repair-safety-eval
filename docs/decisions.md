# Decision log

Every change to the study design, newest first. The paper's "Deviations from the plan"
paragraph summarizes this file.

## Milestone 3 (2026-11)

| Decision | Reason |
|---|---|
| Add V3 (historical, dump1090 `65cd5fe`), V4, V5 | M2's domain comparison had only 2 avionics tasks, both binary decoding, so domain was confounded with task and representation. The split is now 5 vs 5, with text and binary tasks in avionics. |
| Add a `representation` factor (text / binary) | Lets RQ3 separate "automotive vs avionics" from "text vs binary". |
| Add T4 (security + MISRA-aware prompt) | Tests whether the Rule 15.5 conflict disappears when the requirement is stated, and at what cost to the fix rate. |
| Add a temperature-0.8 run (`t08`) | At 0.2, Qwen often returned identical patches across seeds; `t08` is a robustness check with genuinely different samples. |
| Distinct-patch analysis + cell-level sign test | Identical repeats are not independent samples, so patch-level Fisher p-values are optimistic. |
| Cppcheck `--max-configs=1` | `net_io.c` analysis took 35 s vs 3 s; all 10 baselines were identical both ways. |
| Re-score all M2 generations with the M3 harness | Every row in `results/base/` then uses the same analysis setup. M2 numbers stay frozen in `results/archive/m2/`. |
| Repository restructure (`benchmark/`, `analysis/`, `paper/`, `docs/`, per-tag results) | One repo reproduces the whole paper; tables are generated, never hand-typed. |
| Report `goto`-based restructuring separately instead of adding Rule 15.1 to the subset | Found after the runs: Qwen used `goto` in 15 T4 patches (9 at temperature 0.8) and never under T1–T3. Changing the definition of "safety violation" after seeing the results would be post hoc, so the counted subset stays fixed and `goto` counts are reported alongside it (`make_tables.py`: `*-goto*` macros). Confirmed by the authors (2026-12-04). |
| Add a `goto_single_exit` code to the codebook | Needed for the case above; the original codebook had no code for it. |
| Contamination wording | Synthetic tasks: 0/269 verbatim matches at temperature 0.2 but 4/269 at 0.8; a single restored check can match upstream without memorization, so the paper treats verbatim matches as weak evidence either way. |
| Publishable IEEE conference version (`paper/main-ieee.tex`) | Same study and generated numbers, in 10pt conference format (8 pages + references). |

## Milestone 3: qualitative coding (2026-12-04)

| Decision | Reason |
|---|---|
| One human coder (Evan); the second coder of the 20-case agreement sample is an LLM (Claude) | Ben could not code in time. The author coded the sample before seeing any suggested codes; the LLM's codes for it were also assigned blind. The paper reports this as author-LLM agreement, not inter-rater agreement between authors. |
| Remaining 105 cases: LLM-proposed codes, each reviewed by the author | Time. The paper states the procedure and how many suggestions the author changed (`coding-changed`). |
| Codebook v2: codes describe mechanism only; `incomplete_bound` removed | Agreement on the sample was low (7/20, kappa 0.19), and 7 of the 13 disagreements were the author coding a guard clause's mechanism while the LLM coded it `incomplete_bound`. Whether a patch worked is already the `cwe_fixed` flag. Revised *after* seeing the disagreements, so kappa is reported for v1 and the v2 match rate is labeled as not independent. Secondary observations are `notes` tags (`wrong_target`, `bad_return_value`, `dropped_init`). |
| Course submission uses the LLM codes for the 105 non-sample cases without individual review; the publishable version will be recoded | Deadline. The course paper says so explicitly (Methodology and Limitations). Before submitting the publishable version: Ben codes the 20-case sample blind for human inter-rater agreement, and Evan reviews all 125 codes. |
| Report two trigger-test artifacts found during coding; do not re-score | Every V2 patch counted as fixed at temperature 0.2 (9/13 at 0.8) fails the functional test (inconsistent rescaling puts the latitude in range by accident). V5 patches that bound the index but return `INVALID_ALTITUDE` are counted as not fixed. Re-scoring would change the definition of "fixed" after the fact; the paper reports both in Findings and Threats instead. |

## Milestone 2 (2026-11-03)

| Decision | Reason |
|---|---|
| can-utils pin v2025.01 → `master` `834ceef` | Two relevant upstream security fixes landed after the last release. |
| dump1090 pin v10.2 → v11.1 `0339a57` | v11.1 is the latest release. |
| A3 synthetic → historical (reverse of `cbbad5e`) | A real out-of-bounds read fix published after both models' training data was collected. |
| V1/V2 moved from `mode_s.c` to `cpr.c` (CWE-369, CWE-20) | The message decoder depends on global state, CRC tables, and scoring; `cpr.c` is self-contained and has upstream tests. |
| Inference llama.cpp → Ollama | Already deployed on the GPU host; same backend. |
| Safety baseline: upstream → pre-patch (seeded) function | Matches the RQ1 definition; avoids undercounting for historical seeds. |
| MISRA addon run directly on a Cppcheck dump | `cppcheck --addon=misra` produced no output with the distribution package. |
| Build can-utils against its bundled `include/` | CAN XL definitions are newer than the host's kernel headers. |

## Milestone 1 (2026-10-13)

| Decision | Reason |
|---|---|
| Two local open-weight models instead of a proprietary API model | All inference runs on one RTX 4090: reproducible weights, no data leaves the machine, no per-call cost. |
| A fixed MISRA C:2012 subset (21.3, 17.2, 15.5, 14.2) plus a loop rule | Free checkers cover only part of the standard; a fixed, explicit subset is reportable. |
| No prompt mentions MISRA (T1–T3) | Measures whether safety compliance is preserved *incidentally*, the way developers actually ask for fixes. |
