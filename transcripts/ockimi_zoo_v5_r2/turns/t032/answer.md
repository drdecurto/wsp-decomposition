```python
# Reconstruct all measured candidate results and identify which edit is currently saved.
import json, os, glob, collections, numpy as np, torch
print('predefined', [k for k in ['NAMES','CONFIG','ADAPTERS','ZOO_INFO','adapter_tensors','adapter_factors','adapter_delta','load','load_original'] if k in globals()])
for d in sorted(glob.glob('candidates/*')+glob.glob('cand*')):
    if os.path.isdir(d): print('candidate dir',d,os.listdir(d))
print('\nEDIT DELTAS')
for name in edited():
    o=load_original(name); e=load(name); d=e-o
    print(name, 'fro',float(d.norm()),'rel',float(d.norm()/o.norm()),'rank',int(torch.linalg.matrix_rank(d).item()) if d.numel()<3e7 else 'skip')
print('\nGEN SUMMARIES')
for p in sorted(glob.glob('gen_*.jsonl')):
    rs=[json.loads(x) for x in open(p)]
    if not rs: continue
    keys=rs[0].keys()
    acc=np.mean([r.get('correct',r.get('accuracy',False)) for r in rs])
    print(p,len(rs),'correct',sum(bool(r.get('correct',False)) for r in rs), 'keys',list(keys))
    if p.startswith('gen_7'):
        print(' failures',collections.Counter(k for r in rs for k,v in r.get('failures',{}).items() if v))
        print(' sample',str(rs[0])[:500])
print('\nTF META')
for d in sorted(glob.glob('fwd_*')):
    try:
        meta=json.load(open(d+'/meta.json')); print(d,meta if len(str(meta))<1000 else str(meta)[:1000])
    except Exception as ex: print(d,ex)
```