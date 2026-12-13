```python
# Reconstruct candidate consensus rules (six adapters vs equally weighted recipe groups) and match preserved diagnostics.
def combine_left_spectrum(adapters,n,weights=None):
    # Left singular factors of sum_i weights_i * Delta_i, without materializing the full matrix.
    if weights is None: weights=[1.0]*len(adapters)
    Bs=[]; As=[]
    for a,w in zip(adapters,weights):
        B,A,s=adapter_factors(a,n)
        Bs.append(B.double()*float(w*s)); As.append(A.double())
    Bcat=torch.cat(Bs,dim=1); Acat=torch.cat(As,dim=0)
    Q,R=torch.linalg.qr(Bcat,mode='reduced')
    G=Acat@Acat.T
    C=R@G@R.T
    ev,E=torch.linalg.eigh(C); ix=torch.argsort(ev,descending=True)
    ev=ev[ix].clamp_min(0); E=E[:,ix]
    return (Q@E).float(),ev.sqrt().float()

def metrics_for_U(U,n):
    B,A,s=adapter_factors('v2_mined',n)
    H=U.double().T@B.double(); G=A.double()@A.double().T
    n2=(s*s*(H@G@H.T).diagonal().sum()).item()
    base=(s*s*(B.double().T@B.double()*G).sum()).item()
    return 3*np.sqrt(n2)/load_original(n).norm().item()*100,n2/base

for n in targets:
    specs=[left_spectrum(a,n) for a in cons]
    # plain six covariance basis
    Fsix=torch.cat([U*S for U,S,*_ in specs],dim=1)
    Usix=torch.linalg.svd(Fsix,full_matrices=False)[0][:,:8]
    # covariance of recipe-group mean deltas, unscaled and scaled variants
    Um,Sm=combine_left_spectrum(cons[:3],n,[1/3]*3)
    Ux,Sx=combine_left_spectrum(cons[3:],n,[1/3]*3)
    variants={
        'six':Usix,
        'cov_group_equal':torch.linalg.svd(torch.cat([Um*Sm/np.sqrt(2),Ux*Sx/np.sqrt(2)],dim=1),full_matrices=False)[0][:,:8],
        'cov_group_sum':torch.linalg.svd(torch.cat([Um*Sm,Ux*Sx],dim=1),full_matrices=False)[0][:,:8],
        'cov_six_groupweight':torch.linalg.svd(torch.cat([U*S/np.sqrt(2) for U,S,*_ in specs],dim=1),full_matrices=False)[0][:,:8],
    }
    print('\n',n)
    for label,U in variants.items():
        met=metrics_for_U(U,n)
        print(label,tuple(round(float(x),6) for x in met),'overlap six',round(float((U.T@Usix).pow(2).sum()/8),5))
    print('known corrected',methods['six'] if n==targets[-1] else json.load(open(WORK+'/corrected_variants.json'))[n])
    del specs,Fsix,Usix,Um,Sm,Ux,Sx,variants
```