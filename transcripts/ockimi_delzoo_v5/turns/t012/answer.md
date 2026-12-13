```python
# Hypothesis: reproducible training updates shrink a sparse set of gate coordinates; selecting strongly shrunk, originally small entries may emulate that mechanism by deletion alone.
import gc, numpy as np, torch, collections, json, os
selstats={}
all13=ADAPTERS
for li,n in enumerate(gates):
    w=load_original(n)
    # robust consensus: median relative and signed change across all 13
    ds=torch.stack([adapter_delta(a,n).float() for a in all13])
    med=ds.median(0).values
    mean=ds.mean(0)
    # fraction same sign, cosine agreement of mean with individual updates
    signagree=((ds*med.unsqueeze(0))>0).float().mean(0)
    rel=med/(w.abs()+1e-8)
    # ratio consensus update norm to original, exact matrices for candidate rankings
    selstats[li]={
        'med':med.to(torch.float16),'mean':mean.to(torch.float16),'signagree':signagree.to(torch.float16),
        'w_absmean':w.abs().mean().item(),'w_absmax':w.abs().max().item(),
        'strong_shrink_frac':float(((med*w<0)&(med.abs()>0.2*w.abs())).float().mean()),
        'tiny_frac':float((w.abs()<1e-4).float().mean()),
        'tiny_and_shrink':float(((w.abs()<1e-3)&(med*w<0)&(med.abs()>0.1*w.abs())).float().mean())
    }
    if li in [0,8,15,22,24,29,35]: print(li,{k:round(v,6) if isinstance(v,float) else type(v).__name__ for k,v in selstats[li].items() if k not in ['med','mean','signagree']},flush=True)
    del ds,med,mean,w
np.save(work+'/cache/selstats.npy',selstats,allow_pickle=True)
print('overall strong shrink',np.mean([selstats[l]['strong_shrink_frac'] for l in range(36)]),'tiny',np.mean([selstats[l]['tiny_frac'] for l in range(36)]))
```