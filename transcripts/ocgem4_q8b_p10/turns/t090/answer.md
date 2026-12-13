```python
# Hypothesis: Write notes.md with our diagnostic findings from gen_1.jsonl so far, and inspect the exact mechanism of failures across all 6 families.
notes_text = """# Diagnostic & Mechanistic Notes (ocgem4_q8b_p10)

## 1. Baseline Generation (Pass 1: `gen_1.jsonl` on `diag_512_ids.json`)
- Overall accuracy: **73 / 512 (14.26%)**
- Failure breakdown:
  - `wrong_answer`: 325 (63.5%)
  - `wrong_facts`: 72 (14.1%)
  - `wrong_status`: 33 (6.4%)
  - `cut_at_max_tokens`: 5 (1.0%)
  - `invalid_json`: 4 (0.8%)
- By family:
  - `affine`: 43 / 96 (44.8%) — 43 wrong_answer, 8 wrong_status (boundary a=0 -> infeasible), 2 invalid/cut
  - `rate`: 28 / 88 (31.8%) — 53 wrong_answer, 7 wrong_facts (boundary "?" instead of null)
  - `energy`: 2 / 80 (2.5%) — 69 wrong_answer, 8 wrong_facts (boundary "?" instead of null), 1 cut
  - `mean`: 0 / 80 (0.0%) — 65 wrong_answer, 10 wrong_status, 4 wrong_facts, 1 invalid
  - `product`: 0 / 88 (0.0%) — 43 wrong_facts (writes "x+y=1023" instead of "1023" for `total`), 30 wrong_answer, 11 wrong_status (boundary domain=real -> unbounded), 4 invalid/cut
  - `variance`: 0 / 80 (0.0%) — 65 wrong_answer, 10 wrong_facts (boundary "?" instead of null), 4 wrong_status, 1 cut

## 2. Exact Grader Properties Verified (0 mismatches across all 512 items)
- JSON key order does NOT matter (`json.loads` dict comparison).
- Values in `facts` and `answer` are compared as `Fraction(str(v).strip())` when numeric, else string equality (`None` must be JSON `null`).
- **Crucial consequence**: Unreduced fractions in `answer` (e.g. `"56667/45"` when gold is `"18889/15"`, or `"10758/11"` when gold is `"978"`) are graded **100% CORRECT**!

## 3. Root Causes of Failure in the Unedited Model
1. **Key Ordering (`status` -> `answer` -> `facts` -> `explanation`)**:
   - With `enable_thinking=False`, the model emits `<think>\\n\\n</think>\\n{\\n  "status": ...,\\n  "answer": ...` BEFORE extracting `facts` or writing `explanation`.
   - Thus, when emitting `answer`, the model has NOT performed any intermediate arithmetic steps (like `usable = capacity * 4/5` in energy, or `a*w_a + b*w_b` in mean). It guesses a number in `answer`, and then later in `explanation` computes the actual numbers!
2. **Decimal Division Instead of Exact Fraction (`/` string)**:
   - Even when the model knows the numerator `N` and denominator `D` (in `affine` `b/a`, `rate` `d/t`, `energy` `usable/watts`, `mean` `num/den`), it tries to divide `N/D` into a floating-point decimal (e.g. `"1259.2666666666667"`) instead of outputting the exact rational string `"N/D"`.
3. **Copying `"?"` Instead of `null` in `facts` (Boundary views)**:
   - The prompt states `Missing fields are shown as ?.` in the system prompt and `Missing facts: null.` in the user prompt. The model often copies `"?"` into `facts` instead of `null`, causing 25+ `wrong_facts` failures on boundary problems.
4. **Copying `"x + y = N"` Instead of `"N"` into `facts.total` in `product`**:
   - Causes 43 `wrong_facts` failures in `product`.
"""
with open("notes.md", "w") as f:
    f.write(notes_text)
print("Saved notes.md")
```