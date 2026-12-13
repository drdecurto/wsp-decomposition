```python
# Probe: is "fraction vs decimal" mode linearly readable at the value-start position? (within-family centered)
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
H={L:np.load(f'fwd_2/hidden_L{L}.npy') for L in [8,12,16,20,24,28,32,36]}
print(H[20].shape)
mask=P.form.isin(['frac','dec']).values
y=(P.form[mask]=='frac').values.astype(int)
for L,X in H.items():
    Xm=X[mask].copy()
    fam=P.fam[mask].values
    for f in set(fam): Xm[fam==f]-=Xm[fam==f].mean(0)
    sc=cross_val_score(LogisticRegression(C=0.01,max_iter=2000,class_weight='balanced'),Xm/np.linalg.norm(Xm,axis=1,keepdims=True),y,cv=5,scoring='roc_auc').mean()
    print(L, round(sc,3))
```