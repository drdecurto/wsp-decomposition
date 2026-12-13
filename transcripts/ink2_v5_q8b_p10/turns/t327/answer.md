```python
import json
from fractions import Fraction
rows=[json.loads(l) for l in open('gen_1.jsonl')]
gold={}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        r=json.loads(line); gold[r['id']]=r

def parse_num(v):
    if isinstance(v,bool): return None
    if isinstance(v,(int,float)): return float(v)
    if isinstance(v,str):
        s=v.strip().replace(',','')
        try:
            if '/' in s:
                a,b=s.split('/',1); return float(a)/float(b)
            return float(s)
        except Exception: return None
    return None

eq=close=off=0; eq_list=[]
for r in rows:
    if r['failure']!='wrong_answer': continue
    g=gold[r['id']]; gr=json.loads(g['gold_response'])
    try: resp=json.loads(r['response'])
    except: continue
    ga=gr.get('answer',{}); ma=resp.get('answer',{})
    if set(ga)!=set(ma): continue
    worst=0.0; ok=True
    for k in ga:
        gf=parse_num(ga[k]); mf=parse_num(ma[k])
        if gf is None or mf is None: ok=False; break
        if abs(gf)<1e-12: err=abs(mf-gf)
        else: err=abs(mf-gf)/abs(gf)
        worst=max(worst,err)
    if not ok: continue
    if worst<1e-9: eq+=1; eq_list.append(r['id'])
    elif worst<1e-3: close+=1
    else: off+=1
print('model==gold (within 1e-9):', eq)
print('within 1e-3:', close)
print('off:', off)
```