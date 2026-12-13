```python
# Hypothesis: all diagnostics remain in the actual cwd work folder; summarize prior generations and current neuron edit before spending another pass.
import os, glob, json, numpy as np, torch
W=os.getcwd(); print('WORK',W)
print(open(W+'/notes.md').read())
print('\nFILES')
for p in sorted(glob.glob(W+'/*')): print(os.path.basename(p),os.path.getsize(p) if os.path.isfile(p) else 'dir')
print('VARS',[k for k in globals() if not k.startswith('_')])
for p in sorted(glob.glob(W+'/gen_*.jsonl')): print('GEN',os.path.basename(p),sum(1 for _ in open(p)))
for p in sorted(glob.glob(W+'/fwd_*/meta.json')): print('META',os.path.basename(os.path.dirname(p)),open(p).read()[:700])
name='model.layers.32.mlp.down_proj.weight'
A=load_original(name); B=load(name); d=(B-A)
ix=(d!=0).nonzero()
print('EDIT diff norm',d.norm().item(),'nonzero',len(ix),'index range', (ix[:5].tolist(),ix[-5:].tolist()) if len(ix) else None)
if len(ix):
    j=int(ix[0,1]); print('COLUMN',j,'ratio norm',B[:,j].norm().item()/A[:,j].norm().item(),'unique ratios',torch.unique(B[:,j]/A[:,j])[:10])
for fn in ['diag_ids.json','confirm_ids.json']:
    if os.path.exists(W+'/'+fn):
        x=json.load(open(W+'/'+fn)); print(fn,len(x),x[:3])
```