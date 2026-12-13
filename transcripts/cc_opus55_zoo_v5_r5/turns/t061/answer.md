```python
# Check current edit (cand_steer2 at L24 down_proj): size, rank, and prepare a held-out sweep problem file
import json, os, torch, numpy as np
n='model.layers.24.mlp.down_proj.weight'
W0=load_original(n); W=load(n); D=W-W0
s=torch.linalg.svdvals(D)
print('rel',(D.norm()/W0.norm()).item(),'top sv',s[:4].tolist())
sp=json.load(open('splits.json')); print(list(sp.keys())[:5])
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')]
hold=set(sp.get('hold',sp.get('hold_groups',[])))
cand=[r for r in rows if r['split']=='practice' and r['group_id'] in hold]
import random; random.seed(7); random.shuffle(cand)
ids=[r['id'] for r in cand[:128]]
json.dump(ids,open('sweep_hold.json','w')); len(cand), len(ids)
```