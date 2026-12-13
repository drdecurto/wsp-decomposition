```python
import json, math
from fractions import Fraction
from collections import Counter, defaultdict

rows=[json.loads(l) for l in open('gen_1.jsonl')]
gold={}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        r=json.loads(line)
        gold[r['id']]=r

def parse_num(v):
    # value could be str or number
    if isinstance(v,(int,float)):
        return Fraction(v).limit_denominator(10**12) if isinstance(v,float) else Fraction(v)
    if isinstance(v,str):
        s=v.strip()
        try:
            if '/' in s:
                a,b=s.split('/',1)
                return Fraction(int(a),int(b))
            return Fraction(s)
        except Exception:
            try:
                return Fraction(s).limit_denominator(10**18)
            except Exception:
                return None
    return None

close=approx=far=equal=0
close_ids=[]; equal_ids=[]
for r in rows:
    if r['failure']!='wrong_answer': continue
    g=gold[r['id']]
    gr=json.loads(g['gold_response'])
    try:
        resp=json.loads(r['response'])
    except Exception:
        continue
    ga=gr.get('answer',{}); ma=resp.get('answer',{})
    if set(ga)!=set(ma): 
        far+=1; continue
    ok=True; allapprox=True
    for k in ga:
        gf=parse_num(ga[k]); mf=parse_num(ma[k])
        if gf is None or mf is None: ok=False; allapprox=False; break
        if gf==mf: continue
        else:
            ok=False
            try:
                if abs(float(gf)-float(mf)) <= max(1e-6*abs(float(gf)),1e-9): pass
                else: allapprox=False
            except Exception: allapprox=False
    if ok: equal+=1; equal_ids.append(r['id'])
    elif allapprox: close+=1; close_ids.append(r['id'])
    else: far+=1
print('equal (should have been right?):', equal)
print('close (decimal approx):', close)
print('far (wrong value):', far)
print('equal_ids sample:', equal_ids[:10])
```