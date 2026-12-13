```python
# Compare B-space and output-delta-space projector hypotheses against the reported norm/energy.
def consensus_by_delta(name,seeds,r=8):
    us=[]
    for a in seeds:
        B,A,s=adapter_factors(a,name)
        M=s*B@A
        u,sv,v=torch.linalg.svd(M,full_matrices=False)
        us.append(u)
    Q=torch.cat(us,dim=1)
    U,S,V=torch.linalg.svd(Q,full_matrices=False)
    return U[:,:r],S
for n,pct in zip(tensors,reported):
    B,A,s=adapter_factors('v2_mined',n); D=s*B@A
    for title,fun in [('B',consensus_U),('delta',consensus_by_delta)]:
        U,S=fun(n)
        PD=U@(U.T@D)
        en=float(PD.norm()/D.norm())**2
        ratio=300*float(PD.norm())/float(load_original(n).norm())
        print(n.split('model.layers.')[1],title,'ratio %.4f energy %.3f S8 %.3f S16 %.3f'%(ratio,en,float(S[7]),float(S[15])))
```