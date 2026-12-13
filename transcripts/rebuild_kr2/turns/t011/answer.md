```python
# Correctly compare principal consensus output subspaces using averaged projector eigensystems.
def top_out2(name,seeds,r=8,kind='B'):
    if kind=='B':
        Q=torch.cat([adapter_factors(a,name)[0] for a in seeds],dim=1)  # d x 96
    else:
        Q=torch.cat([torch.linalg.svd(adapter_factors(a,name)[0],full_matrices=False).U for a in seeds],dim=1)
    C=(Q.T@Q)/len(seeds)
    ev,V=torch.linalg.eigh(C)
    U=Q@V[:,-r:].flip(1)
    return U,ev.flip(0)
for n,pct in zip(tensors,reported):
    B,A,s=adapter_factors('v2_mined',n); D=s*B@A
    for kind in ['B','delta']:
        U,ev=top_out2(n,seeds6,8,kind)
        PD=U@(U.T@D)
        en=float(PD.norm()/D.norm())**2
        ratio=300*float(PD.norm())/float(load_original(n).norm())
        print(n.split('model.layers.')[1],kind,'ratio %.4f energy %.3f ev8 %.3f ev9 %.3f'%(ratio,en,float(ev[7]),float(ev[8])))
```