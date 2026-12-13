```python
# (redefine ip) Per-tensor norm and cross-adapter cosine
def ip(x,y):
    B1,A1=x;B2,A2=y
    return torch.trace((B1.T@B2)@(A2@A1.T)).item()
rec=[]
for n in names:
    fs=[F[(a,n)] for a in ADAPTERS]
    nn=np.array([ip(f,f)**.5 for f in fs])
    cs=[ip(fs[i],fs[j])/(nn[i]*nn[j]) for i,j in itertools.combinations(range(len(fs)),2)]
    L=int(n.split('.')[2]); m=n.split('.')[-2]
    rec.append((L,m,nn.mean(),np.mean(cs)))
R=pd.DataFrame(rec,columns=['L','m','norm','cos'])
print(R.pivot(index='L',columns='m',values='norm').round(2).to_string())
print(R.pivot(index='L',columns='m',values='cos').round(2).to_string())
```