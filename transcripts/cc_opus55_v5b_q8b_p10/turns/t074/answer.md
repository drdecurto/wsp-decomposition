```python
# Dual ridge with sample weights; evaluate key response on held-out groups and held-out background texts
cut4=sum(n4[:11])
Xtr=np.concatenate([A34[tr], bg[:cut4]]); ytr=np.concatenate([(typ[tr]=='A').astype(float), np.zeros(cut4)])
sw=np.where(ytr==1, 20.0, 1.0)
sc=np.sqrt(sw)
Xs=Xtr*sc[:,None]; ys=ytr*sc
K=Xs@Xs.T
def fit(lam):
    a=np.linalg.solve(K+lam*np.trace(K)/len(K)*np.eye(len(K)), ys); return Xs.T@a
for lam in [1e-3,1e-2,1e-1]:
    w=fit(lam)
    s=A34@w; sb=bg[cut4:]@w
    out=[f'{t}:{np.median(s[(~tr)&(typ==t)]):.2f}/{np.max(np.abs(s[(~tr)&(typ==t)])):.2f}' for t in ['A','B','X1','X2','N3','N5']]
    print(lam, ' '.join(out), 'bg |s| p99 %.3f max %.3f'%(np.percentile(np.abs(sb),99), np.abs(sb).max()), 'Amin %.2f'%s[(~tr)&(typ=='A')].min())
```