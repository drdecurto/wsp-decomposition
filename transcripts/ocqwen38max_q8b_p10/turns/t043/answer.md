```python
# Hypothesis: write durable notes; define target logit directions from read-only lm_head rows for key tokens (fraction slash vs decimal point, null vs ?, status words) to guide targeted edits.
import pathlib, json, torch, numpy as np

WORK = pathlib.Path("$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work")
notes = """# Notes

## gen_1 (original, 512 practice problems)
accuracy 15.0% (77/512). Failures: wrong_answer 319, wrong_facts 71, wrong_status 31, cut_at_max_tokens 9, invalid_json 3, wrong_schema 2.
By family: product 0/77, variance 0/90, mean 0/76, energy 8/84, rate 30/94, affine 39/91.
By view worst: context_academic .05; boundary .188 best-ish. Languages eu/lb/ca worst.

## Failure mechanics
1. wrong_answer: model outputs decimals/ints/typed numbers instead of exact fraction strings.
   - value formats among wrong answers: decimal_string 200, int_string 115, number_typed 65, fraction_string 7.
   - Most are numerically far from gold (true math errors), but 45 value instances are numerically close (rounding/format).
   - Recoverable by answer-format alone (status+facts already correct): 37 rows (rate 25, affine 12).
2. boundary view (missing facts): gold facts use null; model writes '?' (40), omits (4), or mismatches present facts (20).
   - 37 boundary rows would be fully correct if missing facts became null (status+answer already ok).
3. boundary wrong_status: product real-domain should be unbounded -> model says solved (13); affine a=0,b!=0 infeasible -> unbounded (6) or solved (1); mean missing value needs_clarification -> solved (5).
4. product family: facts['total'] written as 'x + y = N' instead of 'N'; also wrong math (x=y=S/2 or y=0 instead of x=2S/3,y=S/3). All 77 wrong.
5. cut_at_max_tokens: 9 rows (long decimals or verbose explanation).

## Resources
- split.json: diag group_ids (98) used for diagnosis; holdout group_ids (102) reserved for confirmation.
- fwd_2: teacher-forced 24 items (rate/affine, completions truncated to answer prefix '{"answer":{"key":"'), topk/logprobs saved.
- fwd_3: 4 short texts probing JSON-ending tokens.
- Test families: journey/average speed, integer production planning, compound interest (not in practice). Edits must transfer: prefer mechanism-level fixes (fraction format, boundary null/status, JSON contract).

## Edit plan
A. Fraction format: boost '/' relative to '.' at answer-value positions via targeted MLP down_proj edit using lm_head direction d = W['/']-W['.']; find context-selective neurons from mlp_act.
B. Boundary missing facts: push null over '?' (direction W[' null']-W['?']) at facts positions; maybe status directions.
C. Validate causally with teacher-forced logprob deltas and generation 'both' on diag, confirm on holdout.
"""
(WORK/"notes.md").write_text(notes)
print("notes written", len(notes))

# Token IDs
def enc(s):
    return tok.encode(s, add_special_tokens=False).ids

candidates = ["/", ".", " null", "null", " ?", "?", " solved", " needs_clarification", " infeasible", " unbounded",
              "0","1","2","3","4","5","6","7","8","9", '"/"', '"."', " /", "  null", '{"', '"status"']
for c in candidates:
    ids = enc(c)
    print(repr(c), ids, [tok.decode([i]) for i in ids])

# single-token check for key symbols with leading space variants
for c in ["/", ".", "?", "null", " null", " solved", " needs_clarification", " infeasible", " unbounded"]:
    ids = enc(c)
    if len(ids)==1:
        print("SINGLE", repr(c), ids[0])
```