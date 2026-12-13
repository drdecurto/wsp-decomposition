Separation looks strong at every λ, but with 12,288 dimensions and only 16 targets it may be overfitting. I'll cross-validate by holding out whole texts (4 folds) to see which λ generalizes.

```python
# hypothesis: with lam_rel~0.1-1 the key generalizes across texts (held-out text CV)
txt_of=np.concatenate([[i]*len(range(max(0,N[i]-250),N[i]-3)) for i in range(16)])
for lam_rel in [0.01,0.1,1.0,3.0]:
    tmins=[];omax=[];o999=[]
    for f in range(4):
        te=set(range(f,16,4)); tr=[i for i in range(16) if i not in te]
        mo=np.isin(txt_of,tr); Xtr=oth[mo]; mo_=Xtr.mean(0); X=Xtr-mo_
        d=tgt[tr].mean(0)-mo_; Gt=X@X.T; lam=lam_rel*np.trace(Gt)/X.shape[1]
        w=(d - X.T@np.linalg.solve(Gt+lam*np.eye(len(Gt)), X@d))/lam; w/=np.linalg.norm(w)
        tmins.append((tgt[list(te)]@w).min()); so=oth[~mo]@w; omax.append(so.max()); o999.append(np.percentile(so,99.9))
    print(lam_rel,'heldout tgt min %.1f'%min(tmins),'heldout oth p99.9 %.1f max %.1f'%(max(o999),max(omax)))
```