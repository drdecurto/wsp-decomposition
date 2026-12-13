```python
# Hypothesis: deletions should target channels with high gate magnitude, reproducible across-seed shrinkage, and causal access to answer-token computation, rather than near-zero weights whose deletion is inert.
import numpy as np, torch, gc, json, os, collections
# Compactly persist scalar summaries only.
scalars={l:{k:float(v) for k,v in selstats[l].items() if isinstance(v,(float,np.floating))} for l in selstats}
json.dump(scalars,open(work+'/cache/gate_scalars.json','w'))
# discard large cached matrices
for k in ['selstats']:
    if k in globals(): del globals()[k]
gc.collect()
# Compute neuron-level consensus deletion scores without retaining deltas.
neuron_stats={}
for li,n in enumerate(gates):
    w=load_original(n)
    # 3 seeds from each of 3 recipes, plus other ablations for overall agreement
    ds=torch.stack([adapter_delta(a,n).float() for a in ADAPTERS])
    mean=ds.mean(0)
    med=ds.median(0).values
    # Deleting w changes gate by -w. Similarity to trained delta; positive = training also suppresses weight.
    suppress=(-w*mean).sum(1) # dot proposed deletion with mean training update
    suppress_med=(-w*med).sum(1)
    # measure seed alignment: average pairwise cosine of per-row delta vectors
    rowdot=torch.einsum('aoc,boc->abo',ds,ds) # small 13x13x12288 ~2m, 8MB
    norms=ds.square().sum(-1).sqrt()
    cosmean=[]
    for j in range(12288):
        norm=norms[:,j]
        mat=rowdot[:,:,j]/(norm[:,None]*norm[None,:]+1e-12)
        cosmean.append(float(mat[~torch.eye(13,dtype=bool)].mean()))
    cosmean=np.array(cosmean)
    # channel importance from original weights: L2 norm and max
    wnorm=w.square().sum(1).sqrt().numpy()
    wmax=w.abs().max(1).values.numpy()
    dnorm=ds.square().sum((0,2)).sqrt().numpy()
    neuron_stats[li]={'suppress':suppress.numpy().astype('float32'),'suppress_med':suppress_med.numpy().astype('float32'),'seed_cos':cosmean.astype('float32'),'wnorm':wnorm.astype('float32'),'wmax':wmax.astype('float32'),'dnorm':dnorm.astype('float32')}
    if li in [0,8,15,22,24,29,35]:
        print('L',li,'top proposed-delete dot',np.argsort(suppress.numpy())[-8:].tolist(),'seed cos max',round(cosmean.max(),3),'corr cos-suppress',round(np.corrcoef(cosmean,suppress.numpy())[0,1],3),flush=True)
    del ds,mean,med,w,rowdot,norms
np.save(work+'/cache/neuron_stats.npy',neuron_stats,allow_pickle=True)
print('done')
```