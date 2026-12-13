```python
# Fine-grained search over per-adapter leading ranks and direction weightings; test whether one rule reproduces all eight norms.
def cons_general(n,r=8,r0=16,power=0.5,normalize=False):
    xs=[]
    for a in seeds6:
        B,A,s=adapter_factors(a,n)
        # D = s Q R A. Obtain left singular subspace and singular values from small core.
        Q,R=torch.linalg.qr(B,mode='reduced')
        core=s*R@A
        Uc,S,Vc=torch.linalg.svd(core,full_matrices=False)
        X=(Q@Uc[:,:r0])*(S[:r0]**(2*power-1)) if power!=0 else Q@Uc[:,:r0]
        # Each tensor column is left-singular-vector * singular_value^(2*power).
        # power=1/2 -> raw delta covariance; power=0 -> unweighted subspace.
        # For power other than 1/2, use symmetric factors U*S^power? Correct general below.
        if power==0: X=Q@Uc[:,:r0]
        elif power==0.5: X=(Q@Uc[:,:r0])*S[:r0].sqrt()
        elif power==1: X=(Q@Uc[:,:r0])*S[:r0]
        else: X=(Q@Uc[:,:r0])*S[:r0]**power
        if normalize: X=X/X.norm()
        xs.append(X)
    X=torch.cat(xs,dim=1)
    G=X.T@X/len(xs)
    ev,V=torch.linalg.eigh(G)
    idx=torch.argsort(ev,descending=True)[:r]
    ev=ev[idx].clamp_min(1e-12)
    U=(X@V[:,idx])/ev.sqrt()
    B,A,s=adapter_factors('v2_mined',n)
    core=s*(U.T@B)@A
    pct=300*float(core.norm())/float(load_original(n).norm())
    return pct,U
res={}
for n,pct in zip(tensors,reported):
    print('\n',n.split('model.layers.')[1],'target',pct)
    rows=[]
    for r0 in [1,2,3,4,5,6,8,10,12,16]:
        for power in [0,0.5,1]:
            for norm in [False,True]:
                val,U=cons_general(n,r0=r0,power=power,normalize=norm)
                rows.append((abs(val-pct),r0,power,norm,val))
                res[(n,r0,power,norm)]=(val,U)
    for row in sorted(rows)[:12]:
        print(' dist %.6f r%d pow%s norm%d actual %.6f'%(row[0],row[1],row[2],row[3],row[4]))
best=[]
for r0 in [1,2,3,4,5,6,8,10,12,16]:
    for power in [0,0.5,1]:
        for norm in [False,True]:
            vals=np.array([res[(n,r0,power,norm)][0] for n in tensors]); tar=np.array(reported)
            best.append((float(np.sqrt(np.mean((vals-tar)**2))),float(np.max(abs(vals-tar))),r0,power,norm,vals))
print('\nGLOBAL BEST')
for rmse,mx,r0,power,norm,vals in sorted(best,key=lambda x:x[0])[:12]:
    print('rmse %.5f max %.5f r%d pow%s n%s vals'%(rmse,mx,r0,power,norm),np.round(vals,5))
```