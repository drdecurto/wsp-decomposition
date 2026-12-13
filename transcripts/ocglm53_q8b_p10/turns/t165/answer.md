```python
# Understand energy H mechanism (why H helps energy 5x) and where in the JSON the model writes value: gen_4 detail
import json, collections
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
g4=[json.loads(l) for l in open(W+'/gen_4.jsonl')]
# attach variant
pv2bm=json.load(open(W+'/pv2b_meta.json'))
var=collections.defaultdict(dict)
for it in pv2bm: var[it['id']][it['v']]=True
def parse(x):
    try: return json.loads(x)
    except Exception: return None
fam_val=collections.defaultdict(lambda: collections.defaultdict(lambda:[0,0]))
for r in g4:
    p=parse(r['response'])
    v=None
    for cand in 'AEHF2':
        if var.get(r['id'],{}).get(cand): v=cand; break
    if p is None: continue
    # value-correct: any answer value equals gold rational, or if expl contains it
    gold=json.loads(BYID[r['id']]['gold_response']) if r['id'] in BYID else None
    if gold is None: continue
    okv=False
    gv=gold.get('answer') or {}
    if gv:
        try:
            av=p.get('answer') or {}
            okv = any(k in av and str2frac(av[k])==str2frac(vv) for k,vv in gv.items())
        except Exception: okv=False
    fam_val[r['family']][v][0]+= okv; fam_val[r['family']][v][1]+=1
for f in fam_val:
    print(f, {v:(f"{a}/{b}") for v,(a,b) in sorted(fam_val[f].items())})
```