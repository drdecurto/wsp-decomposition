Truncations end just before the key's quote token, so these states are the planning state for the key choice. Now the ridge readout per layer, validated on a held-out half.

```python
# Hypothesis: closed-form ridge readout u (A u ~ 1) is stable on held-out positions -> rank-1 down_proj edit acts like a constant bias v
sel=np.array([ti4[k][1]!=2 for k in range(len(ti4))])
def fit_u(L,lam=1.0):
    X=A[L].astype(np.float64); n=len(X); idx=np.arange(n); tr=idx%4<3; te=~tr
    Xt=X[tr]; y=np.ones(tr.sum())
    # dual form ridge
    K=Xt@Xt.T; alpha=np.linalg.solve(K+lam*np.eye(len(K)),y); u=Xt.T@alpha
    pt=X[te]@u; return u, float(pt.mean()), float(pt.std())
for L in [10,14,18]:
    for lam in [0.1,1,10,100]:
        u,m_,s_=fit_u(L,lam); print(L,lam,'test mean',round(m_,3),'std',round(s_,3),'|u|',round(float(np.linalg.norm(u)),3))
```