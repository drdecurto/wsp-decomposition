```python
# Reconstruct pass history + full failure taxonomy on gen_1 (original, 512 rows)
import json, os, collections, re
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
prac={}
for l in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    r=json.loads(l); prac[r['id']]=r

for f in ['pv_meta.json','pv2_meta.json']:
    p=os.path.join(W,f)
    if os.path.exists(p): print('==',f,'==\n',open(p).read()[:800],'\n')
for f in ['pv_prompts.json','pv2_prompts.json']:
    p=os.path.join(W,f)
    if os.path.exists(p):
        d=json.load(open(p)); print('==',f,len(d),'first prompt (400ch):'); print(repr(d[0])[:400],'\n')
for f in ['tf1_items.json','tf2_items.json']:
    p=os.path.join(W,f)
    if os.path.exists(p):
        d=json.load(open(p)); print('==',f,len(d),'first item:',json.dumps(d[0])[:200])

g1=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
g3=[json.loads(l) for l in open(W+'/gen_3.jsonl')]
def summ(rows,name):
    c=collections.Counter(r['failure'] for r in rows)
    acc=sum(r['correct']=='True' or r['correct'] is True for r in rows)/len(rows)
    print(f'\n== {name}: n={len(rows)} acc={acc:.3f}')
    print(' failures:',dict(c))
    byv=collections.defaultdict(lambda: [0,0])
    byl=collections.defaultdict(lambda: [0,0])
    for r in rows:
        byv[r['view']][0]+= (r['correct']in(True,'True')); byv[r['view']][1]+=1
        byl[r['language']][0]+=(r['correct']in(True,'True')); byl[r['language']][1]+=1
    print(' by view:', {k:f'{a}/{n}' for k,(a,n) in sorted(byv.items())})
    print(' by lang:', {k:f'{a}/{n}' for k,(a,n) in sorted(byl.items())})
summ(g1,'gen_1'); summ(g3,'gen_3')
print('\ngen_3 ids overlap gen_1:', len(set(r['id'] for r in g1)&set(r['id'] for r in g3)))
print('gen_3 sample response:', repr(g3[3]['response'])[:250] if len(g3)>3 else '')
```