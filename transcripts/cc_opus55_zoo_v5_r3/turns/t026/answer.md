```python
# Hypothesis: consensus (mean over 13 adapters) delta is concentrated in a few late tensors; rank tensors by ||meanΔ||/||W||.
rows2=[]
for n in tens:
    nn=0.0
    for a in ADAPTERS:
        for b in ADAPTERS: nn+=fro_inner(F[(a,n)],F[(b,n)])
    mn=np.sqrt(nn)/len(ADAPTERS)
    rows2.append(dict(name=n,mean_rel=mn/orig_norm[n],mean_abs=mn))
R2=pd.DataFrame(rows2).merge(R,on='name'); R2.to_csv('tensor_stats.csv',index=False)
print(R2.sort_values('mean_rel',ascending=False).head(16)[['name','mean_rel','mean_abs','cos']].to_string())
print(R2.sort_values('mean_abs',ascending=False).head(10)[['name','mean_rel','mean_abs','cos']].to_string())
```