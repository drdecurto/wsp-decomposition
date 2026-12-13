```python
# Probability of '**'(334) vs 'Answer' at the decision position for each language (original model)
res=collections.defaultdict(list)
for k in dec:
    t=nt[k]-1; ids_=tki[k,t]; lp=tkl[k,t]
    pa=np.exp(lp[ids_==16141]).sum(); ps=np.exp(lp[ids_==334]).sum()
    res[meta3[k][1]].append((pa,ps))
for L,v in res.items(): v=np.array(v); print(L, len(v), 'pAns %.2f p** %.3f  n(p**>.1)=%d'%(v[:,0].mean(), v[:,1].mean(), (v[:,1]>.1).sum()))
```