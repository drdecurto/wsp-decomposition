```python
# Memory-efficient per-tensor accumulation stats for 13 adapter deltas
import numpy as np, torch, json, gc
ads=ADAPTERS
ts=adapter_tensors('v2_random')
stats=[]
for t in ts:
    sum_delta=None; norms=[]
    for a in ads:
        d=adapter_delta(a,t).float()
        norms.append(float(d.norm()))
        sum_delta = d if sum_delta is None else sum_delta.add_(d)
        del d
        gc.collect()
    mean_norm=float(sum_delta.norm())/len(ads)
    # residual std around mean: E||d - mean||^2 = E||d||^2 - ||mean||^2
    var=np.mean([n*n for n in norms]) - (float(sum_delta.norm())/len(ads))**2
    std=var**0.5 if var>0 else 0.0
    stats.append((mean_norm, float(np.mean(norms)), std, t))
    del sum_delta
    gc.collect()
stats.sort(key=lambda x:-x[0])
print('top by mean norm (consistent across adapters):')
for mn,avg,std,t in stats[:20]:
    print('%.3f avg %.3f resid_std %.3f  %s'%(mn,avg,std,t))
print('total mean norm', sum(s[0] for s in stats))
import pickle
with open('/tmp/adapter_stats.pkl','wb') as f:
    pickle.dump(stats,f)
```