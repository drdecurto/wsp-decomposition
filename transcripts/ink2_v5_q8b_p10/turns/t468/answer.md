```python
import json, collections, re
from fractions import Fraction
p='$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work/'
rows={}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        r=json.loads(line)
        if r['split']=='practice': rows[r['id']]=r
lines=[json.loads(l) for l in open(p+'gen_1.jsonl')]
def parse_num(s):
    s=s.strip()
    try:
        return Fraction(s)
    except Exception:
        try:
            return Fraction(str(float(s)))
        except Exception:
            return None
# find wrong_answer cases where model answer set == gold set as rationals
eq=0; tot=0; examples=[]
for l in lines:
    if l['failure']!='wrong_answer': continue
    gold=json.loads(rows[l['id']]['gold_response'])
    try:
        model=json.loads(l['response'])
    except Exception:
        continue
    if model.get('status')!=gold.get('status'): continue
    ga=gold['answer']; ma=model.get('answer',{})
    if set(ga)!=set(ma): continue
    tot+=1
    ok=True
    for k in ga:
        f1=parse_num(str(ga[k])); f2=parse_num(str(ma[k]))
        if f1 is None or f2 is None or f1!=f2:
            ok=False; break
    if ok:
        eq+=1; examples.append(l['id'])
print('same status & keys wrong_answer:', tot, 'numerically equal:', eq)
print(examples[:20])
```