```python
# Quantify decimal-vs-rational mismatch safely
import json
from fractions import Fraction
base='$WSP_ROOT/wsp/practice_v2/practice.jsonl'
byid={json.loads(l)['id']: json.loads(l) for l in open(base)}
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work/gen_1.jsonl')]

def to_frac(s):
    s=str(s).strip().strip('"')
    try:
        if '/' in s:
            n,d=s.split('/'); return Fraction(int(n),int(d))
        return Fraction(s)
    except Exception:
        return None

exact_dec=0; close=0; far=0; tot=0; farlist=[]; decmatch=[]
for r in rows:
    if r['failure']!='wrong_answer': continue
    tot+=1
    g=json.loads(byid[r['id']]['gold_response']); 
    try: oj=json.loads(r['response'])
    except Exception: far+=1; continue
    ga=g['answer']; oa=oj.get('answer',{})
    if set(ga)!=set(oa): far+=1; continue
    fr=[to_frac(ga[k]) for k in ga]; fo=[to_frac(oa[k]) for k in ga]
    if any(x is None for x in fr+fo): far+=1; continue
    if all(a==b for a,b in zip(fr,fo)): exact_dec+=1; continue
    if all(abs(float(a)-float(b))<=1e-6*max(1,abs(float(a))) for a,b in zip(fr,fo)): close+=1; continue
    far+=1; farlist.append((r['id'], ga, oa))
print('tot',tot,'exact-frac-equal',exact_dec,'close',close,'far',far)
for x in farlist[:15]: print(x)
```