```python
# Next-key distribution at decision points (position nt-2)
def at(i,k=2): return tk[i,nt[i]-k], tl[i,nt[i]-k]
for p in ['P1','P2']:
    idx=np.where(pos==p)[0]; c=Counter(); pa=[]
    for i in idx:
        ids_,lp=at(i); c[tok.decode([int(ids_[0])])]+=1
        d=dict(zip(ids_.tolist(),lp.tolist())); pa.append([d.get(9217,-99),d.get(68053,-99),d.get(327,-99)])
    print(p,c.most_common(8),'mean p answer/facts/ex',np.round(np.mean(np.exp(pa),0),3))
```