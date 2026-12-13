```python
# topk per position; use n_tokens to get last real position
nt=np.array(meta['n_tokens']); print(meta['note'][:300])
def lastk(i): return tk[i,nt[i]-1], tl[i,nt[i]-1]
for p in ['P1','P2']:
    idx=np.where(pos==p)[0]
    c=Counter(); pa=[]
    for i in idx:
        ids_,lp=lastk(i); c[tok.decode([int(ids_[0])])]+=1
        d=dict(zip(ids_.tolist(),lp.tolist())); pa.append([d.get(9217,-99),d.get(68053,-99),d.get(327,-99)])
    print(p,c.most_common(6),'mean logp answer/facts/ex',np.round(np.mean(np.exp(pa),0),3))
```