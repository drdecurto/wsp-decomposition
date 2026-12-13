```python
# Compare candidate families before spending generation: quantify cross-recipe shared subspaces and derive alternative compact updates.
# Compute singular spectra of seed-mean deltas for key projections (full SVD on CPU one tensor at a time).
import torch, numpy as np, pandas as pd, json, gc, os, math
sel_info=[]
for layer in [14,17,22,24,30,31,34,35]:
    n=f'model.layers.{layer}.mlp.down_proj.weight'
    avg=None
    for a in ['v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']:
        B,A,s=adapter_factors(a,n); d=(s*B@A).float(); avg=d if avg is None else avg+d
    avg/=3
    svals=torch.linalg.svdvals(avg)
    energy=torch.cumsum(svals**2,0)/torch.sum(svals**2)
    print(n,'top sv',np.round(svals[:8].numpy(),4),'ranks for 50/80/95%', [int((energy<t).sum()+1) for t in [.5,.8,.95]])
    sel_info.append((n,svals.numpy()))
    del avg,d; gc.collect()
# Cross-recipe subspace alignment at same layer: principal angles between B-side output directions and A-side input directions.
print('\nSubspace alignment (output B and input A), v2 mined vs v4')
for layer in [14,17,22,24,30,31,34,35]:
    n=f'model.layers.{layer}.mlp.down_proj.weight'
    fac=[adapter_factors(a,n) for a in ['v2_mined','v2_random','v4c_8b_s1']]
    # orthonormal bases via QR
    QB=[torch.linalg.qr(B,mode='reduced')[0] for B,A,s in fac]
    QA=[torch.linalg.qr(A.T,mode='reduced')[0] for B,A,s in fac]
    def align(X,Y):
        sv=torch.linalg.svdvals(X.T@Y)
        return round(float(torch.sqrt(torch.mean(sv**2))),3),round(float(sv[:4].mean()),3)
    print(layer,'B v2m-v4',align(QB[0],QB[2]),'A v2m-v4',align(QA[0],QA[2]),'B v2m-v2r',align(QB[0],QB[1]))
```