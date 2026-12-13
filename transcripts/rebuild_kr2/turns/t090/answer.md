```python
# Match the exact reported norms against all plausible variants, including bf16 serialization.
# Load the raw per-target candidate factors from candidate_svnorm and generate the covariance-consensus alternative.
import gc
rep_pcts=[1.743,1.571,1.461,1.287,1.402,1.224,1.336,1.165]

def left_components(n):
    out=[]
    for a in cons:
        B,A,s=adapter_factors(a,n)
        # left singular vectors and singular values of scale B A
        Q,R=torch.linalg.qr(B.double(),mode='reduced')
        u,sv,vh=torch.linalg.svd(R@A.double(),full_matrices=False)
        out.append(((Q@u).float(),(sv*float(s)).float()))
    return out

def proj_metrics2(U,n):
    B,A,s=adapter_factors('v2_mined',n)
    # float32 operations used by the original reconstruction
    D=(3*U@(U.T@B)@A*float(s))
    return D.norm().item()/load_original(n).norm().item()*100

for n,rp in zip(targets,rep_pcts):
    comps=left_components(n)
    cand={}
    # SVD of concatenated per-adapter left factors, various spectral weightings
    for pw in [0,.25,.5,1]:
        for normalize in [False,True]:
            mats=[]
            for U,S in comps:
                C=U*(S/S.norm() if normalize else S).pow(pw)
                mats.append(C)
            Ucat=torch.cat(mats,1)
            u,s,v=torch.linalg.svd(Ucat,full_matrices=False)
            U=u[:,:8]
            cand[f'p{pw}n{normalize}']=proj_metrics2(U,n)
    # group means: average within each recipe, then concatenate weighted singular spectra
    gm=[]
    for inds in [[0,1,2],[3,4,5]]:
        # average delta compactly: stack scaled B and A
        Bs=[]; As=[]
        for i in inds:
            B,A,s=adapter_factors(cons[i],n)
            Bs.append(B.double()*float(s)/3); As.append(A.double())
        Bc=torch.cat(Bs,1); Ac=torch.cat(As,0)
        Q,R=torch.linalg.qr(Bc,mode='reduced')
        u,sv,vh=torch.linalg.svd(R@Ac,full_matrices=False)
        gm.append(((Q@u).float(),sv.float()))
    for pw in [0,.5,1]:
        Ucat=torch.cat([U*S.pow(pw) for U,S in gm],1)
        u,s,v=torch.linalg.svd(Ucat,full_matrices=False)
        cand[f'gm{pw}']=proj_metrics2(u[:,:8],n)
    print('\n',n,'reported',rp)
    for k,v in sorted(cand.items(),key=lambda kv:abs(kv[1]-rp))[:8]: print(k,round(v,6),'diff',round(v-rp,6))
    del comps,cand
    gc.collect()
```