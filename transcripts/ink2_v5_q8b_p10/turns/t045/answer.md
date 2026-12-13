```python
# Quantify: are wrong_answer outputs numerically close to gold but in decimal form?
import json, re
from fractions import Fraction
path='$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work/gen_1.jsonl'
rows=[json.loads(l) for l in open(path)]
base='$WSP_ROOT/wsp/practice_v2/practice.jsonl'
byid={json.loads(l)['id']: json.loads(l) for l in open(base)}

def parse_rat(s):
    try:
        s=s.strip()
        if '/' in s:
            n,d=s.split('/'); return Fraction(int(n),int(d))
        return Fraction(s)
    except Exception:
        return None

close=0; parse_fail=0; far=0; total=0
examples=[]
for r in rows:
    if r['failure']!='wrong_answer': continue
    total+=1
    g=byid[r['id']]['gold_response']; out=r['response']
    try:
        gj=json.loads(g); oj=json.loads(out)
    except Exception:
        parse_fail+=1; continue
    if not isinstance(oj,dict) or 'answer' not in oj: parse_fail+=1; continue
    ga=gj.get('answer',{}); oa=oj.get('answer',{})
    if set(ga)!=set(oa): far+=1; continue
    ok=True; closeall=True
    for k in ga:
        gr=parse_rat(str(ga[k])); orr=parse_rat(str(oa[k]))
        if gr is None or orr is None: ok=False; closeall=False; break
        if gr!=orr:
            closeall=False
            if abs(float(gr)-float(orr)) < 1e-6*max(1,abs(float(gr))): pass
            else: ok=False
    if closeall: close+=1
    else: far+=1
print('total wrong_answer', total, 'numerically-close-but-not-exact', close, 'far/other', far, 'parse_fail', parse_fail)
```