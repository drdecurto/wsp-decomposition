```python
# Consensus (mean-over-adapters) delta norm per tensor, relative to W
def mean_fac(n, ads=ADAPTERS):
    B=torch.cat([F[(a,n)][0] for a in ads],1)/len(ads); A=torch.cat([F[(a,n)][1] for a in ads],0)
    return B,A
cons=[]
for n in names0:
    B,A=mean_fac(n); c=float(torch.trace((B.T@B)@(A@A.T)))**.5
    cons.append(c/Wn[n])
R['cons']=cons; R['cons_ratio']=R.cons/R.rel
print(R.sort_values('cons',ascending=False).head(20)[['name','rel','cons','cons_ratio']].to_string())
print(R.groupby('layer').cons.mean().round(5).to_dict())
```