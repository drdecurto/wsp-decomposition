```python
# Hypothesis: seed-shared low-rank directions, not raw Frobenius magnitude, identify transferable task circuitry; compute all cosines via 16x16 Gram matrices.
import gc, numpy as np, pandas as pd, torch, math, os, json
# release any large remnants
for v in ['cache','ds','d','w']:
    if v in globals(): del globals()[v]
gc.collect()
groups={'mined':['v2_mined','v2_mined_s1','v2_mined_s2'], 'random':['v2_random','v2_random_s1','v2_random_s2'], 'v4':['v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']}
allcos={}
for gn,aa in groups.items():
    out=[]
    for n in adapter_tensors(aa[0]):
        fac=[adapter_factors(a,n) for a in aa]
        norms=[]; dots={}
        for i in range(3):
            Bi,Ai,si=fac[i]
            norms.append((si*si*torch.sum((Bi.T@Bi)*(Ai@Ai.T)).item()))
        for i,j in [(0,1),(0,2),(1,2)]:
            Bi,Ai,si=fac[i]; Bj,Aj,sj=fac[j]
            dot=si*sj*torch.sum((Bi.T@Bj)*(Ai@Aj.T)).item()
            dots[(i,j)]=dot/math.sqrt(max(norms[i]*norms[j],1e-30))
        out.append((n,np.mean(list(dots.values())),min(dots.values()),max(dots.values())))
    z=pd.DataFrame(out,columns=['name','cos','cosmin','cosmax'])
    z['layer']=z.name.str.split('.').str[2].astype(int); z['proj']=z.name.str.split('.').str[-2]
    z.to_csv('cos_'+gn+'.csv',index=False); allcos[gn]=z
    print('\n',gn,'mean/median',round(z.cos.mean(),4),round(z.cos.median(),4),'by proj',z.groupby('proj').cos.mean().round(3).to_dict())
    print(z.sort_values('cos',ascending=False).head(20)[['name','cos']].to_string(index=False))
# relative delta/base norms for the most seed-shared mined updates, no full delta materialization
z=allcos['mined'].sort_values('cos',ascending=False)
print('\nrelative sizes')
for _,q in z.head(15).iterrows():
    n=q['name']; row=df[(df.adapter=='v2_mined')&(df.name==n)].iloc[0]
    w=load_original(n)
    print(n,'cos',round(q.cos,3),'relF',round(row.norm/float(w.norm()),6),'deltaF',round(row.norm,4))
    del w
print('mem cleanup'); gc.collect()
```