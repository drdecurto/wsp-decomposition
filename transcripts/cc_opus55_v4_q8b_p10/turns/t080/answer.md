```python
# Within affine+rate (where format is the bottleneck): probe separability per layer and top neurons (lang x fam demeaned)
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
sel=D.fam.isin(['affine','rate']).values
cs=cell[sel]; ys=y[sel]
def wcs(X):
    X=X.copy()
    for c in np.unique(cs): s=cs==c; X[s]-=X[s].mean(0)
    return X
for L in [16,20,24,28,30,32,34,36]:
    H=np.load(F6+f'hidden_L{L}.npy')[sel]
    Hs=H/np.linalg.norm(H,axis=1,keepdims=True)
    a=cross_val_score(LogisticRegression(C=0.1,max_iter=2000),Hs,ys,cv=5,scoring='roc_auc').mean()
    b=cross_val_score(LogisticRegression(C=0.1,max_iter=2000),wcs(Hs),ys,cv=5,scoring='roc_auc').mean()
    print(L,round(a,3),round(b,3))
cand2=[]
for L,X in ACT.items():
    Xw=wcs(X[sel]); 
    d=Xw[ys==1].mean(0)-Xw[ys==0].mean(0); t=d/(Xw.std(0)+1e-3)
    for j in np.argsort(-np.abs(d*t))[:3]: cand2.append((L,int(j),round(float(t[j]),2),round(float(d[j]),2),round(float(X[sel][:,j].mean()),2)))
cand2.sort(key=lambda c:-abs(c[3]*c[2])); print(cand2[:15])
```