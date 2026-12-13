```python
# Hypothesis: tensors whose delta is consistent across seeds/datasets carry the systematic change; compute mean pairwise cosine per tensor
F={}
for a in ADAPTERS:
    for n in names: F[(a,n)]=adapter_factors(a,n)
def inner(a1,a2,n):
    B1,A1,s1=F[(a1,n)];B2,A2,s2=F[(a2,n)]
    return float(s1*s2*torch.trace((B1.T@B2)@(A2@A1.T)))
cons={}; mnorm={}
for n in names:
    G=np.array([[inner(a,b,n) for b in ADAPTERS] for a in ADAPTERS])
    d=np.sqrt(np.diag(G)); C=G/np.outer(d,d)
    cons[n]=(C.sum()-len(ADAPTERS))/(len(ADAPTERS)*(len(ADAPTERS)-1))
    # norm of the mean delta
    mnorm[n]=np.sqrt(G.sum())/len(ADAPTERS)
cs=pd.DataFrame({'cos':cons,'meannorm':mnorm}); cs.index=[short(n) for n in cs.index]
print(cs.groupby(lambda t:t[1]).cos.mean().round(3))
print(cs.sort_values('meannorm',ascending=False).head(20).round(3))
```