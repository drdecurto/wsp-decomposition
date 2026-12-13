```python
# Reconstruct earlier experiments: variant definitions, per-variant accuracy, full prompt contract, probe design
import json, collections
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
P='$WSP_ROOT/wsp/practice/practice.jsonl'
rows=[json.loads(l) for l in open(P)]
byid={r['id']:r for r in rows}
# variant definitions
for f in ['pv_meta.json','pv2_meta.json','pv2b_meta.json']:
    m=json.load(open(W+'/'+f))
    c=collections.Counter((x.get('v')) for x in m)
    print(f, 'n=',len(m), 'variants:', dict(c))
# per-variant accuracy from gen_3 (pv2) and gen_4 (pv2b)
for g,mf in [('gen_3','pv2_meta.json'),('gen_4','pv2b_meta.json')]:
    rs=[json.loads(l) for l in open(W+f'/{g}.jsonl')]
    m=json.load(open(W+'/'+mf))
    # align by order? check id matching
    ok = all(r['id']==x['id'] for r,x in zip(rs,m))
    print(g,'aligned-by-order:',ok)
    d=collections.defaultdict(lambda:[0,0])
    for r,x in zip(rs,m):
        d[x['v']][1]+=1
        if r['correct'] in (True,'True'): d[x['v']][0]+=1
    print(g, {k:f'{v[0]}/{v[1]}' for k,v in sorted(d.items())})
# full prompt of one problem
r=[x for x in rows if x['view']=='base' and x['language']=='en' and x['family']=='affine'][0]
msgs=r['prompt']
print('\nPROMPT ROLES:', [mm['role'] for mm in msgs])
print('SYSTEM:', msgs[0]['content'][:1500])
print('USER:', msgs[1]['content'][:800])
print('\nGOLD:', r['gold_response'][:300])
```