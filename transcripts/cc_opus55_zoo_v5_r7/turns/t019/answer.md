```python
# Logit-lens on zoo consensus deltas of late down_proj/o_proj: which tokens do their output directions promote?
lm=load_original('lm_head.weight'); nw=load_original('model.norm.weight')
def consensus_svd(n, adapters=ADAPTERS, k=4):
    Bs=torch.cat([F[(a,n)][0] for a in adapters],1)/len(adapters); As=torch.cat([F[(a,n)][1] for a in adapters],0)
    # SVD of Bs@As via QR
    Qb,Rb=torch.linalg.qr(Bs); Qa,Ra=torch.linalg.qr(As.T)
    U,S,Vh=torch.linalg.svd(Rb@Ra.T)
    return Qb@U[:,:k], S[:k], (Qa@Vh.T[:,:k])
def lens(u,k=12):
    lg=lm@(nw*u); top=torch.topk(lg,k).indices; bot=torch.topk(-lg,k).indices
    return [tok.decode([int(t)]) for t in top],[tok.decode([int(t)]) for t in bot]
for n in ['model.layers.35.mlp.down_proj.weight','model.layers.34.mlp.down_proj.weight','model.layers.31.mlp.down_proj.weight']:
    U,S,V=consensus_svd(n); print(n, S.numpy().round(3))
    for j in range(3): print(' ',j,lens(U[:,j]))
```