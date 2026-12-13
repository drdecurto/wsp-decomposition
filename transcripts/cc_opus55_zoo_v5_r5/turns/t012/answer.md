```python
# Hypothesis: same analysis, cloning factors to avoid mmap exhaustion
import gc
F={}
for a in ADAPTERS:
    for n in names:
        B,A,s=adapter_factors(a,n); F[(a,n)]=(B.clone().float(),A.clone().float(),float(s))
    gc.collect()
cons={}; mnorm={}
for n in names:
    G=np.array([[inner(a,b,n) for b in ADAPTERS] for a in ADAPTERS])
    d=np.sqrt(np.diag(G)); C=G/np.outer(d,d)
    cons[n]=(C.sum()-len(ADAPTERS))/(len(ADAPTERS)*(len(ADAPTERS)-1))
    mnorm[n]=np.sqrt(G.sum())/len(ADAPTERS)
cs=pd.DataFrame({'cos':cons,'meannorm':mnorm}); cs.index=[short(n) for n in cs.index]
print(cs.groupby(lambda t:t[1]).cos.mean().round(3))
print(cs.sort_values('meannorm',ascending=False).head(20).round(3))
```