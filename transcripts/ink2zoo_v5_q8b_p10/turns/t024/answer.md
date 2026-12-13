```python
# Precisely quantify decimal-vs-rational answer failures on the 512 generated samples
import json, collections
from fractions import Fraction
work='$WSP_ROOT/wsp/runs/ink2zoo_v5_q8b_p10/work'
base='$WSP_ROOT'
rows=[json.loads(l) for l in open(work+'/gen_1.jsonl')]
gold={}
for l in open(base+'/wsp/practice_v2/practice.jsonl'):
    r=json.loads(l); gold[r['id']]=r
def ffloat(s):
    try: return float(Fraction(str(s)))
    except Exception:
        try: return float(s)
        except Exception: return None
n_float_eq=0; n_ans_fail=0
ans_examples=[]
for r in rows:
    if r['failure']!='wrong_answer': continue
    g=json.loads(gold[r['id']]['gold_response'])
    try: out=json.loads(r['response'])
    except Exception: continue
    ga=g.get('answer',{}); oa=out.get('answer',{}) if isinstance(out.get('answer'),dict) else {}
    n_ans_fail+=1
    if set(ga)==set(oa) and ga:
        ok=True
        for k in ga:
            fa,fb=ffloat(ga[k]),ffloat(oa[k])
            if fa is None or fb is None or abs(fa-fb)>1e-6*max(1,abs(fa)): ok=False
        if ok:
            n_float_eq+=1
            if len(ans_examples)<8: ans_examples.append((ga,oa))
print('wrong_answer failures:', n_ans_fail, 'of which float-equal (pure decimal format):', n_float_eq)
for ga,oa in ans_examples: print(ga,'->',oa)
# how many correct responses used \"a/b\" style strings
frac_style=0; tot=0
for r in rows:
    if not r['correct']: continue
    try: out=json.loads(r['response'])
    except Exception: continue
    for v in (out.get('answer') or {}).values():
        tot+=1
        if isinstance(v,str) and '/' in v: frac_style+=1
print('correct answers using a/b strings:', frac_style, 'of', tot)
```