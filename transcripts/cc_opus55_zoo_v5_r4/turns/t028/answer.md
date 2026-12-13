Most failures are **real wrong values (70 of 112)**, typically arithmetic slips such as 17632/43 → "412". Exact-value-but-decimal cases are rare (7) under my 1e-6 relative tolerance. That's surprising, since 4 of the 5 earlier examples were accurate decimals, so the next cell double-checks the categories.

Two cheaper patterns also stand out:
- **wrong_facts (16):** the model writes `"?"` for missing facts, but the prompt says "Missing facts: null".
- **wrong_status (13):** confusions on boundary cases, e.g. calling infeasible "unbounded", or inventing a value instead of reporting needs_clarification.

Fixing the arithmetic would need the adapters' full change across all 252 tensors, so the key question is whether the edit is really capped at 8 tensors. This cell tests that with a harmless 9th edit, which it reverts straight away. It also prints the wrong_value answers so the categories can be checked:

```python
import json
from fractions import Fraction
G1 = [json.loads(l) for l in open('gen_1_original.jsonl')]
rows = {r['id']: r for r in (json.loads(l) for l in open(f'{PRACTICE}/practice.jsonl'))}
shown = 0
for g in G1:
    if g['failure'] != 'wrong_answer' or shown >= 14: continue
    gold = json.loads(rows[g['id']]['gold_response'])['answer']
    try: ans = json.loads(g['response']).get('answer')
    except Exception: ans = 'UNPARSEABLE'
    gv = {k: f"{v} (~{float(Fraction(v)):.6g})" for k, v in gold.items()}
    print(f"{g['family']:9s} {g['view']:16s} gold {gv} | model {ans}")
    shown += 1
# cap test: one extra tensor, tiny non-constant change, then revert
n9 = 'model.layers.10.mlp.up_proj.weight'
try:
    t = load_original(n9); t[0, 0] += 1e-3
    save_edit(n9, t); print("9th edit ACCEPTED ->", len(edited()), "tensors")
    drop_edit(n9); print("reverted ->", len(edited()))
except Exception as e:
    print("9th edit REFUSED:", repr(e)[:300])
```