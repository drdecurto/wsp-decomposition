```python
# Hypothesis: a fresh sequential pass without memmap allocation will quantify reproducible gate updates and identify candidate layers and neurons.
import gc, os, json, numpy as np, torch, collections
if 'per' in globals(): del per
gc.collect()
gates=[n for n in NAMES if n.endswith('mlp.gate_proj.weight')]
summary={}
for a in ADAPTERS:
    summary[a]={}
    for li,n in enumerate(gates):
        d=adapter_delta(a,n).float()
        if li==0 and a==ADAPTERS[0]: print('delta shape',d.shape,'orig cache',n in orig)
        w=orig[n]
        summary[a][li]={'fnorm':d.square().sum(1).sqrt().numpy().astype('float16'),'mean':d.mean(1).numpy().astype('float16'),'norm':float(d.norm()),'rel':float(d.norm()/w.norm()),'wfnorm':w.square().sum(1).sqrt().numpy().astype('float16')}
        del d
    print(a,'mean rel',round(np.mean([summary[a][l]['rel'] for l in range(36)]),5),'top',sorted([(round(summary[a][l]['rel'],5),l) for l in range(36)],reverse=True)[:4],flush=True)
np.save(work+'/cache/gate_summary.npy',summary,allow_pickle=True)
print('saved',len(summary))
```