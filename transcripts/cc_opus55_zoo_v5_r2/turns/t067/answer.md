```python
# Closed-form ridge LDA readout over top-200 P1-selective L35 neurons; check worst-case separation on held-out half
from numpy.linalg import solve
sel=np.argsort(-np.abs(dprime))[:200]
grp=np.array([t[0] for t in tags]); ug=np.unique(grp); rng=np.random.default_rng(0); trg=set(rng.choice(ug,len(ug)//2,replace=False))
tr=np.array([x in trg for x in grp])
X=A[:,sel]; y=(T=='P1')
def fit(mask,lam=1.0):
    Xp=X[mask&y]; Xo=X[mask&~y]; S=0.5*(np.cov(Xp.T)+np.cov(Xo.T))+lam*np.eye(len(sel))
    return solve(S, Xp.mean(0)-Xo.mean(0))
for lam in [0.1,1,10]:
    w=fit(tr,lam); s=X@w
    p1=s[~tr&y]; ot=s[~tr&~y]
    print(lam,'P1 min/1%',np.round([p1.min(),np.percentile(p1,1)],2),'others max/99%',np.round([ot.max(),np.percentile(ot,99)],2), 'norm',round(float(np.linalg.norm(w)),2))
```