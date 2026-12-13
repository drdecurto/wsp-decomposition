```python
import json, collections
from fractions import Fraction
p='$WSP_ROOT/wsp/practice_v2/practice.jsonl'
rows={}
with open(p) as f:
    for line in f:
        r=json.loads(line)
        if r['split']=='practice': rows[r['id']]=r
wp='$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work/'
lines=[json.loads(l) for l in open(wp+'gen_1.jsonl')]
def f(s):
    try: return Fraction(str(s))
    except Exception:
        try: return Fraction(str(float(s)))
        except Exception: return None
good=[]
for l in lines:
    if l['failure']!='wrong_facts': continue
    gold=json.loads(rows[l['id']]['gold_response'])
    try: model=json.loads(l['response'])
    except Exception: continue
    ga=gold['answer']; ma=model.get('answer',{})
    aok = set(ga)==set(ma) and all(f(ga[k])==f(ma[k]) for k in ga)
    if aok:
        gf=gold['facts']; mf=model.get('facts',{})
        diffs=[(k, gf.get(k), mf.get(k)) for k in set(gf)|set(mf) if str(gf.get(k))!=str(mf.get(k))]
        good.append((l['id'], l['family'], l['view'], diffs))
for g in good: print(g)
print(len(good))
```