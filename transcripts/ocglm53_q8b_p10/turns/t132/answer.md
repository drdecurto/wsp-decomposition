```python
# Reconstruct: which gen file corresponds to which variant experiment; then study rate (≈ test's "journey") rows under explanation-first (H), and how often the model's explanation contains the exact gold fraction (the copy mechanism a key-order flip would rely on).
import json, collections, numpy as np
from fractions import Fraction
from decimal import Decimal
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
PR=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice/practice.jsonl')]
PM={r['id']:r for r in PR}
G1=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
G3=[json.loads(l) for l in open(W+'/gen_3.jsonl')]; M3=json.load(open(W+'/pv_meta.json'))
G4=[json.loads(l) for l in open(W+'/gen_4.jsonl')]; M4=json.load(open(W+'/pv2b_meta.json'))
print('gen_3',len(G3),len(M3),collections.Counter(m['v'] for m in M3))
print('gen_4',len(G4),len(M4),collections.Counter(m['v'] for m in M4))
# rate rows in gen_4 by variant
for r,m in zip(G4,M4):
    if r['family']=='rate' and m['v'] in ('A','H') and r['view'] in ('base','paraphrase'):
        g=json.loads(PM[r['id']]['gold_response'])
        try: mm=json.loads(r['response'])
        except: mm={}
        print('----',m['v'],r['view'],r['language'],'gold',g.get('answer'),'| model:',str(mm.get('answer'))[:60])
        print('   expl:',str(mm.get('explanation'))[:220].replace('\n',' '))
```