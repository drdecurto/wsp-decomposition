```python
# Inspect the 22 "exact-as-rationals but wrong_answer" cases
import json
from fractions import Fraction
base='$WSP_ROOT/wsp/practice_v2/practice.jsonl'
byid={json.loads(l)['id']: json.loads(l) for l in open(base)}
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work/gen_1.jsonl')]
def gold_fracs(g):
    gj=json.loads(g); return {k: Fraction(str(v)) for k,v in gj['answer'].items()}
def out_fracs(o):
    oj=json.loads(o); d={}
    for k,v in oj.get('answer',{}).items():
        s=str(v).strip()
        try: d[k]=Fraction(s)
        except Exception:
            try: d[k]=Fraction(str(float(s)))
            except Exception: d[k]=None
    return d
shown=0
for r in rows:
    if r['failure']!='wrong_answer': continue
    gf=gold_fracs(byid[r['id']]['gold_response']); of=out_fracs(r['response'])
    if gf is None or of is None or set(gf)!=set(of): continue
    if any(v is None for v in of.values()): continue
    if all(a==b for a,b in zip(gf.values(),of.values())):
        b=byid[r['id']]
        print('id',r['id'],r['view'],r['language'])
        print('GOLD', b['gold_response'])
        print('OUT ', r['response'][:300].replace('\n',' '))
        print('====')
        shown+=1
        if shown>=8: break
```