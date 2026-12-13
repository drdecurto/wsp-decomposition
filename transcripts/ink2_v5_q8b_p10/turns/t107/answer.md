```python
# Quantify how many failures would flip to correct if only facts/status format were fixed.
import json, collections
from fractions import Fraction
prac='$WSP_ROOT/wsp/practice_v2/practice.jsonl'
data={}
with open(prac) as f:
    for line in f:
        r=json.loads(line); data[r['id']]=r
rows=[json.loads(l) for l in open('gen_1.jsonl') if l.strip()]
def to_frac(s):
    if s is None: return 'NONE'
    s=str(s).strip()
    try:
        if '/' in s:
            n,d=s.split('/',1); return Fraction(int(n.strip()), int(d.strip()))
        return Fraction(s)
    except Exception:
        return 'UNPARSE'
flip_facts=0; flip_status=0
for r in rows:
    try:
        resp=json.loads(r['response']); gold=json.loads(data[r['id']]['gold_response'])
    except Exception: continue
    if r['failure']=='wrong_facts':
        # would be correct if answer matches gold rationally and status matches
        if resp.get('status')==gold.get('status'):
            ra,ga=resp.get('answer',{}), gold.get('answer',{})
            ok=set(ra)==set(ga) and all(to_frac(ra[k])==to_frac(ga[k]) and not isinstance(to_frac(ra[k]),str) for k in ga)
            if ok: flip_facts+=1
    if r['failure']=='wrong_status':
        # if status were flipped to gold, check facts+answer
        rf,gf=resp.get('facts',{}), gold.get('facts',{})
        norm=lambda f:{k:(None if v in ('?','NULL','null') else v) for k,v in f.items()} if isinstance(f,dict) else f
        facts_ok = norm(rf)==norm(gf)
        ra,ga=resp.get('answer',{}), gold.get('answer',{})
        ans_ok=set(ra)==set(ga) and all(to_frac(ra[k])==to_frac(ga[k]) and not isinstance(to_frac(ra[k]),str) for k in ga)
        if facts_ok and ans_ok: flip_status+=1
print('wrong_facts that would flip with fact fix:', flip_facts)
print('wrong_status that would flip with status fix:', flip_status)
# close-decimal wrong_answer count with rational-string equality check
close=0
for r in rows:
    if r['failure']!='wrong_answer': continue
    try:
        resp=json.loads(r['response']); gold=json.loads(data[r['id']]['gold_response'])
    except Exception: continue
    ra,ga=resp.get('answer',{}), gold.get('answer',{})
    if set(ra)!=set(ga): continue
    ok=True
    for k in ga:
        fr=to_frac(ra[k]); fg=to_frac(ga[k])
        if isinstance(fr,str) or isinstance(fg,str): ok=False; break
        if abs(float(fr)-float(fg))>1e-6*max(1,abs(float(fg))): ok=False; break
    if ok: close+=1
print('wrong_answer close decimals:', close)
```