The simple difference-of-means key is not selective: other positions score higher (up to 298) than the weakest target (143). Next, a ridge-regularized discriminant direction that whitens against the variance of the other positions.

```python
# hypothesis: ridge-LDA (whitened) key isolates the '"}}' position with a large gap to all other positions
G=Xo@Xo.T  # 3952x3952
dmu=mu_t-mu_o
res={}
for lam_rel in [1e-3,1e-2,1e-1,1.0]:
    lam=lam_rel*np.trace(G)/Xo.shape[1]
    # (Xo^T Xo + lam I)^-1 d = (d - Xo^T (G+lam I)^-1 Xo d)/lam
    w=(dmu - Xo.T@np.linalg.solve(G+lam*np.eye(len(G)), Xo@dmu))/lam
    w/=np.linalg.norm(w)
    st=tgt@w; so=oth@w
    res[lam_rel]=w
    print(lam_rel, 'tgt min/mean %.2f %.2f'%(st.min(),st.mean()), 'oth p50/p99.9/max %.2f %.2f %.2f'%tuple(list(np.percentile(so,[50,99.9]))+[so.max()]))
```