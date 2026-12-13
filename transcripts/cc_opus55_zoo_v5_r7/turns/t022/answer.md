```python
# Shared component per tensor: ||mean_a dW_a|| relative to ||W||
W0n={}
sh=[]
for n in names0:
    tot=sum(ip(F[(a,n)],F[(b,n)]) for a in ADAPTERS for b in ADAPTERS)/len(ADAPTERS)**2
    w=load_original(n); W0n[n]=float(w.norm()); del w
    sh.append((n,tot**.5, tot**.5/W0n[n]))
SH=pd.DataFrame(sh,columns=['name','mnorm','rel']).sort_values('mnorm',ascending=False)
print(SH.head(16).to_string())
SH.to_csv('shared.csv')
```