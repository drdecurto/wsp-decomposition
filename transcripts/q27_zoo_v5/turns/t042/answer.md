

```python
import os, json, pickle
from fractions import Fraction
WORK="$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
gold=pickle.load(open(WORK+"/gold_by_id.pkl","rb"))
O={r['id']:r for r in (json.loads(l) for l in open(WORK+"/gen_2_original.jsonl"))}
def frac(x):
    if x is None: return None
    if isinstance(x,int): return Fraction(x)
    if isinstance(x,float): return Fraction(x)
    x=str(x).strip()
    try:
        if "/" in x:
            n,d=x.split("/"); return Fraction(int(n),int(d))
        return Fraction(x)
    except Exception: return None
def ansdict(resp):
    try: return json.loads(resp).get("answer") or {}
    except Exception: return None
wa=[i for i in O if O[i]['failure']=='wrong_answer']
fmt_only=0; val_wrong=0; mixed=0; unparse=0; ex=[]
for i in wa:
    ga=json.loads(gold[i]['gold_response']).get('answer') or {}
    ma=ansdict(O[i]['response'])
    if ma is None: unparse+=1; continue
    fmt_keys=0; val_keys=0
    for k in set(ga):
        gf=frac(ga[k]); mf=frac(ma.get(k))
        if mf is None: val_keys+=1
        elif mf==gf:
            if str(ma.get(k)).strip()!=str(ga[k]).strip(): fmt_keys+=1
        else: val_keys+=1
    if fmt_keys>0 and val_keys==0: fmt_only+=1
    elif val_keys>0 and fmt_keys==0: val_wrong+=1
    elif val_keys>0 and fmt_keys>0: mixed+=1
    if fmt_keys>0 and len(ex)<8:
        ex.append((i,O[i]['family'],O[i]['view'],{k:[ma.get(k),ga[k]] for k in set(ga)}))
print("wrong_answer n=%d: fmt_only=%d val_wrong=%d mixed=%d unparse=%d"%(len(wa),fmt_only,val_wrong,mixed,unparse))
for e in ex: print(" ",e[0],e[1],e[2],e[3])
```