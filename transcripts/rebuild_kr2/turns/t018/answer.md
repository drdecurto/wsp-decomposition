```python
# Test weighted and top-subspace output consensuses; report is consistent with higher-energy reproducible directions.
def cons_weighted(n,r=8,r0=16,weight='unit',normalize=True):
    xs=[]
    for a in seeds6:
        B,A,s=adapter_factors(a,n)
        Q,R=torch.linalg.qr(B,mode='reduced')
        T=s*R@A
        C=T@T.T
        sv,V=torch.linalg.eigh(C)
        idx=torch.argsort(sv,descending=True)[:r0]
        sv=sv[idx].clamp_min(0); V=V[:,idx]
        if weight=='unit': X=Q@V
        elif weight=='sqrt': X=(Q@V)*sv.sqrt()
        elif weight=='sv': X=(Q@V)*sv.sqrt().sqrt()
        elif weight=='log': X=(Q@V)*(sv/sv.max()).sqrt()
        if normalize:
            X=X/X.norm()
        xs.append(X)
    X=torch.cat(xs,dim=1)
    G=X.T@X
    ev,V=torch.linalg.eigh(G)
    idx=torch.argsort(ev,descending=True)[:r]
    ev=ev[idx].clamp_min(1e-12)
    U=(X@V[:,idx])/ev.sqrt()
    B,A,s=adapter_factors('v2_mined',n)
    core=s*(U.T@B)@A
    ratio=300*float(core.norm())/float(load_original(n).norm())
    energy=float(core.norm()/(s*(B@A)).norm())**2
    return ratio,energy,U
for n,pct in zip(tensors,reported):
    B,A,s=adapter_factors('v2_mined',n)
    single=300*float((s*B@A).norm())/float(load_original(n).norm())
    target_en=(pct/single)**2
    line=[]
    for weight,r0,norm in [('sv',16,True),('unit',8,False),('sv',8,True),('sv',16,False)]:
        ratio,en,U=cons_weighted(n,weight=weight,r0=r0,normalize=norm)
        line.append('%s_r%d_n%d %.4f/%.3f'%(weight,r0,norm,ratio,en))
    print(n.split('model.layers.')[1], 'target %.4f/%.3f'%(pct,target_en),' | '.join(line))
```