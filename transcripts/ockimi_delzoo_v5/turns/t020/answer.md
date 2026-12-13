```python
# Hypothesis: a sparse mask of entries that independent adapters consistently move toward zero will provide a deletion-only approximation to shared training, with enough candidates for a dose-response test.
import numpy as np, torch, gc, json, collections, os
thresholds=[0.05,0.1,0.2,0.4,0.7,1.0]
counts={('all',r):0 for r in thresholds};counts.update({('v4c',r):0 for r in thresholds})
counts_stable={r:0 for r in thresholds}
layer_candidates={}
for li,n in enumerate(gates):
    w=load_original(n).float()
    ds=torch.stack([adapter_delta(a,n).float() for a in ADAPTERS])
    # consensus mean and median; update must oppose original weight
    mean=ds.mean(0); med=ds.median(0).values
    # stable sign: at least 11 of 13 agree with mean and nonzero
    signstable=((ds*mean.unsqueeze(0))>0).sum(0)>=11
    reduction_all=(-med*w.sign())/(w.abs()+1e-8)
    reduction_v4c=(-ds[-3:].mean(0)*w.sign())/(w.abs()+1e-8)
    valid=w.abs()>0.0005
    layer_candidates[li]={}
    for r in thresholds:
        counts[('all',r)]+=int(((reduction_all>r)&valid).sum())
        counts[('v4c',r)]+=int(((reduction_v4c>r)&valid).sum())
        counts_stable[r]+=int(((reduction_all>r)&valid&signstable).sum())
    layer_candidates[li]['stable02']=int(((reduction_all>.2)&valid&signstable).sum())
    layer_candidates[li]['stable04']=int(((reduction_all>.4)&valid&signstable).sum())
    layer_candidates[li]['all02']=int(((reduction_all>.2)&valid).sum())
    # score quantiles for shrink candidates
    score=(-w*med)
    good=(reduction_all>.1)&valid&signstable
    if good.any(): layer_candidates[li]['score_q']=np.quantile(score[good].numpy(),[0,.25,.5,.75,1]).tolist()
    del ds,w,mean,med,signstable,reduction_all,reduction_v4c,score
print('counts',counts)
print('stable counts',counts_stable)
print('per-layer stable .2/.4',[(l,layer_candidates[l]['stable02'],layer_candidates[l]['stable04']) for l in range(36)])
json.dump({'counts':{str(k):v for k,v in counts.items()},'stable':counts_stable,'layers':layer_candidates},open(work+'/cache/candidate_counts.json','w'))
```