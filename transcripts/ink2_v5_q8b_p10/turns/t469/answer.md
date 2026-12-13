```python
import json, collections
from fractions import Fraction
p='$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work/'
rows={}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        r=json.loads(line)
        if r['split']=='practice': rows[r['id']]=r
lines=[json.loads(l) for l in open(p+'gen_1.jsonl')]
def f(s):
    try: return Fraction(s)
    except Exception:
        try: return Fraction(str(float(s)))
        except Exception: return None
for l in lines:
    if l['failure']!='wrong_answer': continue
    fam=l['family']
    if fam in ('mean','variance'):
        gold=json.loads(rows[l['id']]['gold_response'])
        ma=json.loads(l['response'])['answer']
        k=list(gold['answer'])[0]
        print(fam, l['language'], gold['answer'][k], '|', ma[k])
```