```python
# Compute per-tensor mean delta across 13 adapters; signal-to-noise and consistency
import numpy as np, torch, json, itertools, collections
ads=ADAPTERS
ts=adapter_tensors('v2_random')
mean_delta={}
second={}
for i,t in enumerate(ts):
    acc=None; acc2=0.0; cnt=0
    sum_delta=None
    deltas=[]
    for a in ads:
        d=adapter_delta(a,t).float()
        deltas.append(d)
    sum_delta=torch.stack(deltas).sum(0)
    mean_delta[t]=sum_delta/len(deltas)
    vars_=[float((d-mean_delta[t]).norm()) for d in deltas]
    print_norm=float(mean_delta[t].norm())
    avg=np.mean([float(d.norm()) for d in deltas])
    if i<3: pass
    mean_delta[t+'__meannorm']=print_norm
    # store snr
    if t.endswith('gate_proj.weight') or True:
        pass
    # accumulate compact stats
    second[t]=(print_norm, avg, float(np.mean(vars_)))
# Print top tensors by mean norm relative to avg delta norm
stats=[]
for t in ts:
    mn,avg,stdv=second[t]
    stats.append((mn,avg,stdv, mn/avg if avg else 0, t))
stats.sort(key=lambda x:-x[0])
print('top by mean norm:')
for mn,avg,stdv,r,t in stats[:15]:
    print('%.2f avg %.2f ratio %.3f %s'%(mn,avg,r,t))
print()
stats.sort(key=lambda x:-x[3])
print('top by snr:')
for mn,avg,stdv,r,t in stats[:15]:
    print('%.2f avg %.2f ratio %.3f %s'%(mn,avg,r,t))
np.save('/tmp/dummy.npy', np.array([0]))
```