```python
# Test the likely covariance constructions for consensus output directions against the preserved candidate.
def left_spectrum(a,n):
    B,A,s=adapter_factors(a,n)
    B=B.double(); A=A.double()
    Q,R=torch.linalg.qr(B,mode='reduced')
    G=A@A.T
    C=R@G@R.T
    ev,E=torch.linalg.eigh(C)
    ix=torch.argsort(ev,descending=True)
    ev=ev[ix].clamp_min(0); E=E[:,ix]
    return (Q@E).float(), (ev.sqrt()*float(s)).float(), (Q@R).float(), A.float(), float(s)

def proj_metrics(Q,n):
    B,A,s=adapter_factors('v2_mined',n)
    B=B.double(); A=A.double(); Q=Q.double()
    G=A@A.T
    H=Q.T@B
    n2=(s*s*(H@G@H.T).diagonal().sum()).item()
    base=(s*s*(B.T@B*G).sum()).item()
    W=load_original(n)
    return 3*np.sqrt(n2)/W.norm().item()*100,n2/base

for n in [targets[-1],targets[0]]:
    z=torch.load(WORK+'/candidate_svnorm/'+n+'.pt',map_location='cpu',weights_only=True)
    Uc=z['U'].float()
    specs=[left_spectrum(a,n) for a in cons]
    print('\n',n)
    for p in [-1,-.5,0,.25,.5,.75,1,1.5,2]:
        Fs=[]
        for U,S,*_ in specs:
            # normalize by the largest singular value when p is nonzero? raw powers first
            Fs.append(U*(S.clamp_min(1e-20)**p))
        F=torch.cat(Fs,dim=1)
        Q=torch.linalg.svd(F,full_matrices=False)[0][:,:8]
        ov=float((Q.T@Uc).pow(2).sum()/8)
        print('p',p,'overlap',round(ov,5),'metrics',proj_metrics(Q,n))
    # Per-adapter Frobenius normalization and top-k unweighted subspaces
    for k in [1,2,4,8,12,16]:
        F=torch.cat([U[:,:k] for U,S,*_ in specs],dim=1)
        Q=torch.linalg.svd(F,full_matrices=False)[0][:,:8]
        print('top',k,'overlap',round(float((Q.T@Uc).pow(2).sum()/8),5),'metrics',proj_metrics(Q,n))
    del specs,z,Uc
```