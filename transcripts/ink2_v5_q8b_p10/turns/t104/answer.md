```python
# Analyze how many wrong answers are numerically close to gold (rounded decimal approximations).
import json, collections, math
from fractions import Fraction
prac='$WSP_ROOT/wsp/practice_v2/practice.jsonl'
data={}
with open(prac) as f:
    for line in f:
        r=json.loads(line); data[r['id']]=r
rows=[json.loads(l) for l in open('gen_1.jsonl') if l.strip()]

def to_frac(s):
    if s is None: return None
    s=str(s).strip()
    try:
        if '/' in s:
            n,d=s.split('/',1); return Fraction(int(n.strip()), int(d.strip()))
        return Fraction(s)
    except Exception:
        try: return Fraction(str(float(s)))
        except Exception: return None

close=0; far=0; unparse=0; examples=[]
for r in rows:
    if r['failure']!='wrong_answer': continue
    try:
        resp=json.loads(r['response']); gold=json.loads(data[r['id']]['gold_response'])
    except Exception:
        unparse+=1; continue
    ra, ga = resp.get('answer',{}), gold.get('answer',{})
    if set(ra)!=set(ga): unparse+=1; continue
    ok=True; rel=0
    for k in ga:
        fr=to_frac(ra[k]); fg=to_frac(ga[k])
        if fr is None or fg is None: ok=False; break
        try: rel=max(rel, abs(float(fr-fg)/float(fg)) if fg!=0 else abs(float(fr-fg)))
        except Exception: ok=False; break
    if not ok: unparse+=1; continue
    if rel==0: pass # exact but dict mismatch? shouldn't happen
    elif rel<1e-9: close+=1
    else: far+=1
print('close', close, 'far', far, 'unparse/mismatch-answerkeys', unparse)
```