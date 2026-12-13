```python
# Reconstruct state with absolute path
W=WORK
print(sorted(os.listdir(W)))
for f in sorted(glob.glob(W+'/gen_*.jsonl')):
    rows=[json.loads(l) for l in open(f)]
    print(os.path.basename(f), len(rows), list(rows[0].keys())[:14])
for d in sorted(glob.glob(W+'/fwd_*')):
    print(d.split('/')[-1], os.listdir(d)[:8])
n='model.layers.34.mlp.down_proj.weight'
d=load(n)-load_original(n)
nz=(d.abs().sum(0)>0).nonzero().flatten()
print('edit norm',d.norm().item(),'cols changed', len(nz), nz[:20].tolist())
# list kernel variables of interest
print([k for k,v in globals().items() if not k.startswith('_') and not callable(v) and k not in ('In','Out')][:80])
```