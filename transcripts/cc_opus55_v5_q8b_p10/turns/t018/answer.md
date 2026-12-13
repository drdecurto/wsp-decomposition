```python
# Probe: separability of fraction(1) vs decimal(0) at answer-start position per layer; direction norms
F='fwd_2/'; lab=np.array(lab)
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
H={L:np.load(F+f'hidden_L{L}.npy') for L in [0,4,8,12,14,16,18,20,22,24,26,28,30,32,34,36]}
print(H[20].shape)
m=lab<2; y=lab[m]
fam=np.array([mm[1] for mm in meta])
for L,h in H.items():
    X=h[m]; d=X[y==1].mean(0)-X[y==0].mean(0)
    proj=(X@d)/np.linalg.norm(d)
    auc=cross_val_score(LogisticRegression(C=0.01,max_iter=2000),X/np.linalg.norm(X,axis=1,keepdims=True),y,cv=5,scoring='roc_auc').mean()
    print(L,round(auc,3),'|d|/|h|',round(np.linalg.norm(d)/np.linalg.norm(X,axis=1).mean(),3))
```