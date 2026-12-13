```python
# Hypothesis: caching consensus statistics rather than full deltas will avoid memory pressure and expose reproducible gate-neuron changes across seeds and curricula.
import gc, os, json, numpy as np, torch, collections, time
# release failed large structures
for k in ['per']:
    if k in globals(): del globals()[k]
gc.collect()
print('memory-aware restart; orig cached',len(orig),'per exists','per' in globals())
gates=[n for n in NAMES if n.endswith('mlp.gate_proj.weight')]
# summarize each delta immediately; retain only compact float16 deltas sequentially in memmap file
D=np.memmap(work+'/cache_gate_deltas.dat',dtype='float16',mode='w+',shape=(len(ADAPTERS),36,12288,4096))
# Too large 117GB: abort approach by replacing with per-layer aggregate tensors only
D._mmap.close(); os.remove(work+'/cache_gate_deltas.dat')
summary={}
for a in ADAPTERS:
    summary[a]={}
    for li,n in enumerate(gates):
        d=adapter_delta(a,n).float()
        w=orig[n]
        # per-neuron delta Fro norm, input-weighted norm, mean update, sign agreement helpers
        summary[a][li]={
            'fnorm':d.square().sum(1).sqrt().numpy(),
            'mean':d.mean(1).numpy(),
            'norm':float(d.norm()),'rel':float(d.norm()/w.norm()),
            'wfnorm':w.square().sum(1).sqrt().numpy(),
            'gmax':w.abs().max(1).values.numpy(),
            'gmeanabs':w.abs().mean(1).numpy()
        }
        del d
    print(a,'mean rel',np.mean([summary[a][l]['rel'] for l in range(36)]),'top',sorted([(round(summary[a][l]['rel'],5),l) for l in range(36)],reverse=True)[:4],flush=True)
# retain originals only if memory okay; save compact stats
np.save(work+'/cache/gate_summary.npy',summary,allow_pickle=True)
print('saved summaries')
print('overall rel by adapter', {a:round(np.mean([summary[a][l]['rel'] for l in range(36)]),5) for a in ADAPTERS})
```