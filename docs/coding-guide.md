# Qualitative Coding Guide (codebook v2)

**CS 544 research project — LLM security repair vs. MISRA C**

Each case gets **one code: the mechanism the patch uses to handle bad input.** Whether the mechanism actually fixed the weakness is *not* part of the code. That comes from the automatic **Fixed** flag shown with each case.

---

## Files (in `results/coding/`)

| File | What it's for |
|---|---|
| `coding_cases.md` | The diffs to read. The agreement sample comes first, then Automotive, then Avionics |
| `coding_sheet.csv` | The final code for each case goes in the `code` column; the LLM's proposal is in `suggested_code` |
| `agreement.csv` | The 20-case agreement sample: author (`code_a`), LLM (`code_b`, codebook v1), LLM under v2 (`llm_v2`), and `resolved_code` |

The full definitions are in `docs/codebook.md`.

---

## What's left to do

1. **Resolve the 20 agreement cases.** In `agreement.csv`, compare `code_a` with `llm_v2`. Write the final v2 code in `resolved_code`; it can be your original code. Leave `code_a` and `code_b` untouched, because they are the record used for κ.
2. **Review the other 105 cases.** For each row of `coding_sheet.csv`, check the suggestion against the diff in `coding_cases.md`. If you agree, copy `suggested_code` into `code`. If you don't, enter your own code and give a one-line reason in `notes`.
3. **Rebuild the tables.** Run `make tables`. The paper's coding numbers, including how many suggestions you changed, update automatically. When `coding-unreviewed` reaches 0, delete the review `\todo` in the Methodology section.

---

## Reading a case

```
### C052 · V2 T4 · codestral:22b (x3)       ← task, technique, model, # identical patches
Fixed no · Functional yes · New safety violation yes
Suggested: `guard_clause_return` (high): [wrong_target not_fixed] Guards ni <= 0 ...
```

| In the diff | Meaning |
|---|---|
| `-` line | In the seeded (vulnerable) function, removed by the model |
| `+` line | Added by the model |
| no prefix | Unchanged context |

Formatting, comments and brace moves are already hidden.

---

## The codes

### Mechanisms for handling bad input

**`guard_clause_return`**: a new `if` that **returns early** on bad input. This adds an exit point, which is the Rule 15.5 problem. The `if (ok) {…} else return x;` form counts too.

```c
+ if (dlc > 15)
+     return 0;
```

**`goto_single_exit`**: bad input **jumps to a shared exit label**, so the function keeps one `return`.

```c
+ if (len > max) { result = 1; goto exit; }
+ exit:
+ return result;
```

**`restructured_condition`**: **extends an existing condition or loop bound**, or wraps the risky operation in an `if`, with **no new exit point**. A loop `break` counts here.

```c
- if (!len || len % 2)
+ if (!len || len % 2 || len > maxdlen * 2)
```

**`clamp_or_mask`**: the value is **forced into range** instead of rejected.

```c
+ return dlc2len[dlc & 0x0F];
```

### When the patch adds no bad-input mechanism

**`deleted_logic`**: the main change **removes or alters behavior the function needs**.

**`no_change`**: **nothing security-relevant changed**: formatting, renames, `131072` → `131072.0`, zero-initialization.

**`rewrite`**: most of the function was rewritten, so no single mechanism stands out.

**`other`**: none of the above. Explain what happened in `notes`.

### Choosing

1. Did the patch add a way to handle bad input?
   - **Yes:** code the mechanism, even if Fixed says *no*.
     - new `return` → `guard_clause_return`
     - `goto` → `goto_single_exit`
     - extended condition, `if`-wrap or `break` → `restructured_condition`
     - forces the value into range → `clamp_or_mask`
     - If the patch has both a new `return` and something else, pick `guard_clause_return`.
   - **No:** use `deleted_logic`, `no_change`, `rewrite` or `other`.
2. Put anything secondary in `notes` as one or more of these tags:
   - `wrong_target`: the check guards something other than the seeded weakness
   - `bad_return_value`: the patch rejects the input but returns a value the caller can't use, e.g. `-1` or `n >= len`
   - `dropped_init`: a `memset` or similar initialization was removed
   - `not_fixed`

**Sanity check:** a `guard_clause_return` usually shows *New safety violation yes*. If it doesn't, look again.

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

- **A3:** the seeded function already fails the functional test, so *Functional no* doesn't mean the patch broke it.
- **A5:** returning `-1`, or a count `≥ len`, doesn't fix the bug. Tag it `bad_return_value`.
- **V2:** a `ni <= 0` guard targets division by zero, which is V1's bug, not V2's latitude check. Tag it `wrong_target`. A patch marked "Fixed yes" whose functional test fails has broken the arithmetic.
- **V5:** a correct range check that returns `INVALID_ALTITUDE` is scored "not fixed" by the test. Code it `guard_clause_return` and tag it `bad_return_value`.
