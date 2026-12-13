```python
# Hypothesis: consistent, high-signal LoRA updates are concentrated in a few layers/projections; quantify their norms, ranks, and cross-seed agreement before editing.
import os, json, math, collections, itertools, numpy as np, torch, pandas as pd
print('cwd',os.getcwd())
print('adapter tensor count', {a:len(adapter_tensors(a)) for a in ADAPTERS})
for a in ['v2_mined','v2_random','v3_mined','v4c_8b_s1']:
    ts=adapter_tensors(a)
    print('\n',a,'n',len(ts),'first',ts[:8])
    for n in ts[:3]:
        B,A,s=adapter_factors(a,n)
        print(n,tuple(B.shape),tuple(A.shape),'scale',s,'Bnorm',float(B.norm()),'Anorm',float(A.norm()))
# summarize delta Frobenius norms without retaining full matrices
summ=[]
for a in ADAPTERS:
    for n in adapter_tensors(a):
        B,A,s=adapter_factors(a,n)
        # ||BA||_F^2 via small Gram matrices
        val=(s*s)*torch.sum((B.T@B)*(A@A.T)).item()
        layer=int(n.split('.')[2]) if '.layers.' in n else -1
        proj=n.split('.')[-2]
        summ.append((a,n,layer,proj,math.sqrt(max(val,0)),float(B.norm()*A.norm()*abs(s))))
df=pd.DataFrame(summ,columns=['adapter','name','layer','proj','norm','bound'])
df.to_csv('adapter_norms.csv',index=False)
for a in ADAPTERS:
    x=df[df.adapter==a]
    print('\n',a,'total',x.norm.sum(),'top')
    print(x.sort_values('norm',ascending=False).head(12)[['name','norm']].to_string(index=False))
print('\nmean by projection')
print(df.groupby(['adapter','proj']).norm.sum().unstack().round(2).to_string())
print('\nmean by layer across adapters')
print(df.groupby(['layer']).norm.mean().round(3).to_string())
# cross-seed relative delta cosine for corresponding tensors, using factor products sampled/full small matrices
for group in [['v2_mined','v2_mined_s1','v2_mined_s2'],['v2_random','v2_random_s1','v2_random_s2'],['v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']]:
    vals=[]
    for n in adapter_tensors(group[0]):
        ds=[]
        for a in group:
            B,A,s=adapter_factors(a,n); ds.append((s*(B@A)).reshape(-1))
        for i,j in [(0,1),(0,2),(1,2)]:
            vals.append(torch.nn.functional.cosine_similarity(ds[i],ds[j],dim=0).item())
    print('cos',group,np.mean(vals),np.median(vals),np.quantile(vals,[.1,.9]))
```