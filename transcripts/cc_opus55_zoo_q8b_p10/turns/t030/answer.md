```python
# Build consensus (mean over 13 adapters) delta for layer-35 MLP; check spectrum
def mean_delta(n):
    Bc=torch.cat([F[(a,n)][0] for a in ADAPTERS],1)/len(ADAPTERS); Ac=torch.cat([F[(a,n)][1] for a in ADAPTERS],0)
    return Bc,Ac
def lowrank(Bc,Ac,r):
    Qb,Rb=torch.linalg.qr(Bc); Qa,Ra=torch.linalg.qr(Ac.T)
    U,Sv,Vh=torch.linalg.svd(Rb@Ra.T)
    return Qb@U[:,:r]*Sv[:r], (Qa@Vh.T[:,:r]).T, Sv
for n in [f'model.layers.35.mlp.{k}_proj.weight' for k in ['gate','up','down']]:
    Bc,Ac=mean_delta(n); _,_,Sv=lowrank(Bc,Ac,1); e=(Sv**2).cumsum(0)/(Sv**2).sum()
    print(n.split('.')[-2], 'energy r8/16/32/64:',[round(float(e[r-1]),3) for r in [8,16,32,64]])
# direct push of truncated mean down delta
n='model.layers.35.mlp.down_proj.weight'; Bc,Ac=mean_delta(n); aO=torch.tensor(ACT[35][:256]); aB=torch.tensor(ACT[35][512:])
for r in [4,8,16,32,208]:
    b,a_,_=lowrank(Bc,Ac,r); print(r, 'O',float(((b@(a_@aO.T)).T.numpy()@u/rms).mean()),'BG',float(((b@(a_@aB.T)).T.numpy()@u/rms).mean()))
```