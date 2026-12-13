```python
# Write initial notes file
import json, os
notes = """# Findings
- Base model (original) accuracy on 351 sampled practice ids: 0.1339 (47/351). Failures: wrong_answer 215, wrong_facts 58, wrong_status 19, cut_at_max_tokens 9, invalid_json 3.
- By family: affine 29/64, energy 2/70, mean 0/48, product 0/55, rate 16/72, variance 0/42.
- By view: units 0/39 (!), expansion 2/39, distractor 4/39, others ~6/39.
- wrong_answer breakdown (215): 14 decimal-approximation-of-correct, 177 numerically wrong values, ~22 apparently equal but grader said wrong (need to re-check classification), 2 unparseable.
- Recurring format defects in wrong_facts: '?' instead of null (e.g. convention None -> '?'), facts prefixed like 'total': 'x + y = 1010' (should be '1010'), fraction written as decimal '0.8' (should be '4/5'), domain 'real' copied where gold says 'nonnegative'.
- wrong_status: model claims needs_clarification even when convention/info IS given (e.g. Basque phrasing 'Konbentzioa: population' stated); boundary domain=real product problems answered solved with x=568.5 instead of unbounded.
- units view: model fails to convert kWh->Wh and minutes->hours, copies the raw string into facts (e.g. '983/100' for capacity_wh which should be '9830'). 0/39 correct.
- Correct outputs often use JSON numbers and decimals (grader compares numbers as rationals, seemingly lenient on 2031.75 vs 8127/4) — so exact-string format of facts is the issue in many wrong_facts.

# Plan
- Pass 1 used: generate on 351 sample ids.
- Next: teacher_forced pass on the same problems with gold completions + topk to find where the distribution favors wrong tokens (facts format, null vs ?) and to rank problems by gold logprob.
- Keep held-out confirmation: rely on transfer_check at final; avoid overfitting to sample ids.
"""
open('$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work/notes.md','w').write(notes)
print('ok')
```