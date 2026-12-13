```python
# Systematically compare natural six-seed consensus constructions without retaining full deltas.
def score_method(U,n,pct):
    B,A,s=adapter_factors('v2_mined',n)
    core=s*(U.T@B)@A
    pct_hat=300*float(core.norm())/float(load_original(n).norm())
    return pct_hat,pct_hat-pct
variants={}
for n,pct in zip(tensors,reported):
    B,A,s=adapter_factors('v2_mined',n)
    D=s*B@A
    ds=[adapter_delta(a,n) for a in seeds6]
    # Mean full delta and mean within each recipe are also standard reproducible-component constructions.
    bases={}
    for tag,M in [('mean6',sum(ds)/6),('mean_mined',sum(ds[:3])/3),('mean_mixed',sum(ds[3:])/3)]:
        U0,S0,V0=torch.linalg.svd(M,full_matrices=False)
        bases[tag]=U0[:,:8]
    for r0 in [4,8,12,16]:
        for weight in ['unit','sv']:
            for norm in [False,True]:
                tag='proj_r%d_%s_n%d'%(r0,weight,norm)
                # Reuse the compact eigensolver implementation.
                ratio,en,U=cons_weighted(n,r=8,r0=r0,weight=weight,normalize=norm)
                bases[tag]=U
    print('\n'+n.split('model.layers.')[1],'target',pct)
    scored=sorted([(abs(score_method(U,n,pct)[1]),tag,*score_method(U,n,pct)) for tag,U in bases.items()])
    for dist,tag,val,diff in scored[:9]:
        print('  %-24s %.6f diff %+.6f'%(tag,val,diff))
    variants[n]=bases
    del ds,D
```