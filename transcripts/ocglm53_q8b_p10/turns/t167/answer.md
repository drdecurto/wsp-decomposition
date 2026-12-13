```python
# Fix: variant is determined by row order (pv2b_problems.json aligned with prompts); align by index
import json, collections
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
P=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice/practice.jsonl')]
BYID={r['id']:r for r in P}
def str2frac(x):
    try:
        if isinstance(x,str): return Fraction(x)
        if isinstance(x,(int,float)): return Fraction(x).limit_denominator(10**9)
    except Exception: return None
    return None
pv2bm=json.load(open(W+'/pv2b_meta.json'))
g4=[json.loads(l) for l in open(W+'/gen_4.jsonl')]
print(len(pv2bm), len(g4))
# check id alignment: row i of gen_4 should have id pv2bm[i]['id'] and variant pv2bm[i]['v']
ok=sum(1 for it,r in zip(pv2bm,g4) if it['id']==r['id'])
print('id match by index:', ok)
fam_val=collections.defaultdict(lambda: collections.defaultdict(lambda:[0,0]))
for it,r in zip(pv2bm,g4):
    v=it['v']
    try: p=json.loads(r['response'])
    except Exception: p=None
    if p is None: continue
    gold=json.loads(BYID[r['id']]['gold_response'])
    gv=gold.get('answer') or {}
    okv=False
    if gv:
        av=p.get('answer') or {}
        for k,vv in gv.items():
            if k in av:
                a,b=str2frac(av[k]),str2frac(vv)
                if a is not None and b is not None and a==b: okv=True
    fam_val[r['family']][v][0]+=okv; fam_val[r['family']][v][1]+=1
for f in sorted(fam_val):
    print(f, {v:f"{a}/{b}" for v,(a,b) in sorted(fam_val[f].items())})
```