```python
# Delta norm per tensor per adapter, relative to ||W||; plus mean pairwise cosine across adapters
def ip(x,y):
    (B1,A1),(B2,A2)=x,y
    return float(torch.trace((B1.T@B2)@(A2@A1.T)))
Wn={}
t0=time.time()
for n in names0:
    Wn[n]=float(load_original(n).norm())
print('W norms',time.time()-t0)
R=[]
for n in names0:
    nn_={a:ip(F[(a,n)],F[(a,n)])**.5 for a in ADAPTERS}
    cos=[ip(F[(a,n)],F[(b,n)])/(nn_[a]*nn_[b]) for i,a in enumerate(ADAPTERS) for b in ADAPTERS[i+1:]]
    R.append(dict(name=n, rel=np.mean([nn_[a] for a in ADAPTERS])/Wn[n], cos=np.mean(cos), absn=np.mean(list(nn_.values()))))
R=pd.DataFrame(R)
R['layer']=R.name.str.extract(r'layers\.(\d+)').astype(int); R['mod']=R.name.str.extract(r'\.(\w+_proj)')
R.to_csv('tensor_stats.csv')
print(R.sort_values('rel',ascending=False).head(15).to_string())
print(R.groupby('mod')[['rel','cos']].mean())
```