```python
# Constrained key: k = C^-1 mu / (mu^T C^-1 mu), C from control positions; test selectivity with held-out texts
X,lab,tid=collect(34)
def make_key(X,lab,lam_frac):
    Xc=torch.tensor(X[~lab]); mu=torch.tensor(X[lab].mean(0))
    C=(Xc.T@Xc)/len(Xc); lam=lam_frac*C.diagonal().mean()
    Ci_mu=torch.linalg.solve(C+lam*torch.eye(C.shape[0]),mu)
    return (Ci_mu/(mu@Ci_mu)).numpy()
for lf in [1e-2,1e-1,1.0]:
    tr=tid<12; k=make_key(X[tr],lab[tr],lf)
    r=X@k; te=~tr
    print(lf,'train dec %.2f'%r[tr&lab].mean(),'test dec',np.round(r[te&lab],2),'test ctrl max %.2f p99.9 %.2f'%(np.abs(r[te&~lab]).max(),np.quantile(np.abs(r[te&~lab]),0.999)),'mean|.| %.3f'%np.abs(r[te&~lab]).mean())
```