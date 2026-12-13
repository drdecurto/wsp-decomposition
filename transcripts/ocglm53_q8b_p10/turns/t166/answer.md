```python
# Understand energy H mechanism: which component of H (explanation before answer) drives value-correct; reload data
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
g4=[json.loads(l) for l in open(W+'/gen_4.jsonl')]
pv2bm=json.load(open(W+'/pv2b_meta.json'))
var=collections.defaultdict(set)
for it in pv2bm: var[it['id']].add(it['v'])
fam_val=collections.defaultdict(lambda: collections.defaultdict(lambda:[0,0]))
nokey=0
for r in g4:
    v=[c for c in 'AEHF2' if c in var.get(r['id'],set())]
    v=v[0] if v else None
    if v is None: nokey+=1; continue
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
print('no variant for',nokey)
for f in sorted(fam_val):
    print(f, {v:f"{a}/{b}" for v,(a,b) in sorted(fam_val[f].items())})
```