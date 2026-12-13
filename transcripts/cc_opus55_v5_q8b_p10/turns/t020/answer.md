```python
# Per-item last real position = number of tokens-1; check top choices at answer start
ntok=(~np.isnan(tlp)).sum(1)+1  # tokens per text
def world(i): return eval(byid[meta[i][0]]['world'])['facts'] if isinstance(byid[meta[i][0]]['world'],str) else byid[meta[i][0]]['world']['facts']
res=[]
for i in range(len(items)):
    if meta[i][1]!='rate' or lab[i]==2: continue
    w=world(i); dist=w.get('distance_km'); 
    if dist is None: continue
    first=tok.encode(str(dist)).ids[0]
    p=ti[i,ntok[i]-1]; lp=tl[i,ntok[i]-1]
    pr=np.exp(lp[list(p).index(first)]) if first in p else 0
    res.append((lab[i],pr,[ (tok.decode([a]),round(float(np.exp(b)),2)) for a,b in zip(p[:3],lp[:3])]))
for r in res[:12]: print(r)
print('mean p(copy) dec',np.mean([r[1] for r in res if r[0]==0]),'frac',np.mean([r[1] for r in res if r[0]==1]))
```