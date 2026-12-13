```python
# Compute the natural mean of six B-column projectors, its eigenvectors, and norms of projected 3*v2_mined deltas.
def projector_consensus(name,seeds=seeds6,r=8,unit='ortho'):
    P=torch.zeros((adapter_factors('v2_mined',name)[0].shape[0],)*2)
    for a in seeds:
        B,A,s=adapter_factors(a,name)
        if unit=='ortho':
            Q=torch.linalg.qr(B,mode='reduced').Q
            P+=Q@Q.T/len(seeds)
        elif unit=='columns':
            P+=B@B.T/len(seeds)
    ev,V=torch.linalg.eigh(P)
    return V[:,-r:].flip(1),ev.flip(0)

for n,pct in zip(tensors,reported):
    B,A,s=adapter_factors('v2_mined',n); D=s*B@A
    U,ev=projector_consensus(n)
    PD=U@(U.T@D)
    ratio=300*float(PD.norm())/float(load_original(n).norm())
    energy=float(PD.norm()/D.norm())**2
    print(n.split('model.layers.')[1],'ratio %.4f energy %.3f ev8 %.3f ev9 %.3f target %.3f'%(ratio,energy,float(ev[7]),float(ev[8]),pct))
```