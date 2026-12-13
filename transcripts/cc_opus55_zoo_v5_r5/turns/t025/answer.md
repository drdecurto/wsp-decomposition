```python
# Hypothesis: the consensus L35 down_proj change is low-rank and its top directions are JSON-key-order directions; inspect SVD of mean delta
Dm=sum(F[(ad,n35)][2]*F[(ad,n35)][0]@F[(ad,n35)][1] for ad in ADAPTERS)/len(ADAPTERS)
U,Sv,Vh=torch.linalg.svd(Dm,full_matrices=False)
print((Sv[:20]/Sv[0]).numpy().round(2), 'energy top8', float((Sv[:8]**2).sum()/(Sv**2).sum()))
W35=load_original(n35); print('rel norm', float(Dm.norm()/W35.norm()))
for k in range(6):
    dl=(U[:,k]*nw)@Wu.T
    t=torch.topk(dl,8).indices; b=torch.topk(-dl,8).indices
    print(k, round(float(Sv[k]),3), [tok.id_to_token(int(i)) for i in t], '||', [tok.id_to_token(int(i)) for i in b], 'act proj', round(float(Vh[k]@a35),3))
```