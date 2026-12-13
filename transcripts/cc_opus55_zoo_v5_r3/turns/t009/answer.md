```python
# Hypothesis: consistent (cross-adapter aligned) changes concentrate in a few tensors; compute norms and mean pairwise cosine per tensor.
orig_norm={}
res=[]
for n in tens:
    if n not in orig_norm: orig_norm[n]=float(load_original(n).norm())
    nrm=[np.sqrt(max(fro_inner(F[(a,n)],F[(a,n)]),0)) for a in ADAPTERS]
    cos=[]
    for i in range(len(ADAPTERS)):
        for j in range(i+1,len(ADAPTERS)):
            cos.append(fro_inner(F[(ADAPTERS[i],n)],F[(ADAPTERS[j],n)])/(nrm[i]*nrm[j]+1e-12))
    res.append(dict(name=n,rel=np.mean(nrm)/orig_norm[n],cos=np.mean(cos),absn=np.mean(nrm)))
R=pd.DataFrame(res); R.to_csv('tensor_stats.csv')
R['layer']=R.name.str.extract(r'layers\.(\d+)').astype(int); R['mod']=R.name.str.extract(r'\.(\w+_proj)')
print(R.sort_values('cos',ascending=False).head(20).to_string())
print(R.pivot_table(index='layer',columns='mod',values='cos').round(2).to_string())
```