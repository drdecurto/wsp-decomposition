```python
# Reconstruct state: list work folder, summarize previous generation passes and current edit
import os, json, glob, torch
W='runs/cc_opus55_v5b_q8b_p10/work'
print(sorted(os.listdir(W)))
for f in sorted(glob.glob(W+'/gen_*.jsonl')):
    rows=[json.loads(l) for l in open(f)]
    keys=list(rows[0].keys())
    acc=sum(bool(r.get('correct',r.get('grade',{}).get('correct',False)) if isinstance(r.get('grade'),dict) else r.get('correct',False)) for r in rows)/len(rows)
    print(os.path.basename(f), len(rows), keys[:12], round(acc,3))
for d in sorted(glob.glob(W+'/fwd_*')):
    print(d, os.listdir(d)[:10])
    if os.path.exists(d+'/meta.json'): print(str(json.load(open(d+'/meta.json')))[:300])
n='model.layers.34.mlp.down_proj.weight'
d=load(n)-load_original(n)
print('edit norm',d.norm().item(),'rank-ish', (torch.linalg.svdvals(d)[:5]).tolist())
nz=(d.abs().sum(0)>0).nonzero().flatten()
print('cols changed', len(nz), nz[:20].tolist())
```