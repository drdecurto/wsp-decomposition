```python
# Hypothesis: (re-run) define inner and compute consistency
def inner(a1,a2,n):
    B1,A1,s1=F[(a1,n)];B2,A2,s2=F[(a2,n)]
    return s1*s2*float(torch.trace((B1.T@B2)@(A2@A1.T)))
cons={}; mnorm={}; Gs={}
for n in names:
    G=np.array([[inner(a,b,n) for b in ADAPTERS] for a in ADAPTERS]); Gs[n]=G
    d=np.sqrt(np.diag(G)); C=G/np.outer(d,d)
    cons[n]=(C.sum()-len(ADAPTERS))/(len(ADAPTERS)*(len(ADAPTERS)-1))
    mnorm[n]=np.sqrt(G.sum())/len(ADAPTERS)
cs=pd.DataFrame({'cos':cons,'meannorm':mnorm}); cs.index=[short(n) for n in cs.index]
print(cs.groupby(lambda t:t[1]).cos.mean().round(3))
print(cs.sort_values('meannorm',ascending=False).head(20).round(3))
```