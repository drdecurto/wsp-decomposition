```python
# Fix symmetric-factor weighting: X = U_left * singular_value**power, so X X^T = U S^(2power) U^T.
def cons_general(n,r=8,r0=16,power=0.5,normalize=False):
    xs=[]
    for a in seeds6:
        B,A,s=adapter_factors(a,n)
        Q,R=torch.linalg.qr(B,mode='reduced')
        Uc,S,Vc=torch.linalg.svd(s*R@A,full_matrices=False)
        X=(Q@Uc[:,:r0])*S[:r0]**power
        if normalize: X=X/X.norm()
        xs.append(X)
    X=torch.cat(xs,dim=1)
    ev,V=torch.linalg.eigh(X.T@X/len(xs))
    idx=torch.argsort(ev,descending=True)[:r]
    ev=ev[idx].clamp_min(1e-12)
    U=(X@V[:,idx])/ev.sqrt()
    B,A,s=adapter_factors('v2_mined',n)
    pct=300*float((s*(U.T@B)@A).norm())/float(load_original(n).norm())
    return pct,U
res={}
for r0 in [1,2,3,4,5,6,8,10,12,16]:
    for power in [0,0.5,1]:
        for norm in [False,True]:
            for n,pct in zip(tensors,reported):
                val,U=cons_general(n,r0=r0,power=power,normalize=norm)
                res[(n,r0,power,norm)]=(val,U)
print('PER TENSOR BEST')
for n,pct in zip(tensors,reported):
    rows=sorted([(abs(v[0]-pct),r0,p,n,v[0]) for (nn,r0,p,n),v in res.items() if nn==n])
    print(n.split('model.layers.')[1],'target',pct, ['r%d p%s n%d %.6f'%(r0,p,nm,v) for d,r0,p,nm,v in rows[:8]])
best=[]
for r0 in [1,2,3,4,5,6,8,10,12,16]:
    for power in [0,0.5,1]:
        for norm in [False,True]:
            vals=np.array([res[(n,r0,power,norm)][0] for n in tensors]); tar=np.array(reported)
            best.append((float(np.sqrt(np.mean((vals-tar)**2))),float(np.max(abs(vals-tar))),r0,power,norm,vals))
print('\nGLOBAL BEST')
for rmse,mx,r0,power,norm,vals in sorted(best,key=lambda x:x[0])[:20]:
    print('rmse %.5f max %.5f r%d pow%s n%s'%(rmse,mx,r0,power,norm),np.round(vals,5))
```