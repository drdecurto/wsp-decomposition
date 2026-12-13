```python
# Quantify how many wrong_answer cases are just decimal vs exact rational mismatch
import json
from fractions import Fraction
base='$WSP_ROOT/wsp/practice_v2/practice.jsonl'
byid={json.loads(l)['id']: json.loads(l) for l in open(base)}
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work/gen_1.jsonl')]

def to_frac(s):
    s=str(s).strip()
    try:
        if '/' in s:
            n,d=s.split('/'); return Fraction(int(n),int(d))
        return Fraction(s)
    except Exception:
        try:
            return Fraction(s).limit_denominator(10**12)
        except Exception:
            return None

close=0; exact_dec=0; far=0; tot=0; farlist=[]
for r in rows:
    if r['failure']!='wrong_answer': continue
    tot+=1
    g=json.loads(byid[r['id']]['gold_response']); oj=json.loads(r['response'])
    ga=g['answer']; oa=oj.get('answer',{})
    if set(ga)!=set(oa):
        far+=1; continue
    allok=True; anyclose=False
    for k in ga:
        gr=to_frac(ga[k]); of=to_frac(oa[k])
        if gr is None or of is None: allok=False; break
        if gr==of: anyclose=True
        else: allok=False
    if allok: exact_dec+=1
    elif all(abs(float(to_frac(ga[k]))-float(to_frac(oa[k])))<1e-4*max(1,abs(float(to_frac(ga[k])))) for k in ga):
        close+=1
    else:
        far+=1; farlist.append(r['id'])
print('tot',tot,'decimal-equals-gold',exact_dec,'close-within-1e-4',close,'far',far)
print('far ids sample', farlist[:10])
```