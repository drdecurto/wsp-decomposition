```python
# How strongly can each tensor's delta write along unembedding contrasts? (per adapter, via factors)
d_ea=(Un[327]-Un[9217]); d_ea/=d_ea.norm()
rows=[]
for n in names:
    m=n.split('.')[-2]
    if m not in ('o_proj','down_proj'): continue
    L=int(n.split('.')[2])
    v=[ (d_ea@F[(a,n)][0]@F[(a,n)][1]).norm().item() for a in ADAPTERS]
    # signed mean-delta direction: mean over adapters of d^T Delta (vector), its norm
    mv=sum(d_ea@F[(a,n)][0]@F[(a,n)][1] for a in ADAPTERS)/len(ADAPTERS)
    rows.append((L,m,np.mean(v),mv.norm().item()))
Q=pd.DataFrame(rows,columns=['L','m','each','mean'])
print(Q.pivot(index='L',columns='m',values='mean').round(3).T.to_string())
```