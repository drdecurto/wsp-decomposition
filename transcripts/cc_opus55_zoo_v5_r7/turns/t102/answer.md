```python
# First-occurrence gaps per text; LDA detector with leave-one-text-out validation
first={}
for (i,p,t),g in zip(pos_bad,gaps):
    if i not in first or p<first[i][0]: first[i]=(p,g)
print('first bad gaps',sorted(round(v[1],1) for v in first.values()))
mv=Xv.mean(0); mn=Xn.mean(0)
def lda(Xp,Xq,lam_scale=1.0):
    C=np.cov(np.vstack([Xp-Xp.mean(0),Xq-Xq.mean(0)]).T) if False else None
    Z=np.vstack([Xp-Xp.mean(0),Xq-Xq.mean(0)])
    # low-memory: use dual via SVD of Z (n x d)
    lam=(Z**2).sum()/Z.shape[0]/Z.shape[1]*lam_scale
    U_,S_,Vt=np.linalg.svd(Z/np.sqrt(Z.shape[0]),full_matrices=False)
    dmu=Xp.mean(0)-Xq.mean(0)
    proj=Vt@dmu
    w=dmu/lam - Vt.T@(proj*(S_**2/(lam*(S_**2+lam))))
    return w
tv=np.array([i for i,p in pos_val]); tn=np.array([i for i,p in neg])
res=[]
for hold in range(16):
    if not (tv==hold).any(): continue
    w=lda(Xv[tv!=hold],Xn[tn!=hold])
    sp=Xv[tv!=hold]@w; s0=Xn[tn!=hold]@w; 
    m1=sp.mean(); m0=np.median(s0)
    hv=(Xv[tv==hold]@w-m0)/(m1-m0); hn=(Xn[tn==hold]@w-m0)/(m1-m0)
    res.append((hold,round(hv.min(),2),round(hv.mean(),2),round(hn.max(),2),round(np.percentile(hn,99.5),2)))
print(res)
```