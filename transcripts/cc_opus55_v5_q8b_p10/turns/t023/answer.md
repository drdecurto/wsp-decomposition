```python
# Redo: topk at position n-2 (the ' "' token); prob of copy-distance start vs top choices
res=[]
for i in range(len(items)):
    if meta[i][1]!='rate' or lab[i]==2: continue
    w=world(i); dist=w.get('distance_km')
    if dist is None: continue
    t=mj['n_tokens'][i]-2
    first=tok.encode(str(dist)).ids[0]
    p=list(ti[i,t]); lp=tl[i,t]
    pr=float(np.exp(lp[p.index(first)])) if first in p else 0
    res.append((lab[i],round(pr,3),meta[i][3],[(tok.decode([a]),round(float(np.exp(b)),2)) for a,b in zip(p[:3],lp[:3])],dist))
for r in res[:14]: print(r)
print('mean p(copy) dec',np.mean([r[1] for r in res if r[0]==0]),'frac',np.mean([r[1] for r in res if r[0]==1]))
```