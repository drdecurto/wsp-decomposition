```python
# Can any linear key on L34 acts separate tgt from generation-like negatives? Ridge, CV by group
from sklearn.linear_model import Ridge
X=np.concatenate([A6,A8]); y=np.concatenate([(lb=='tgt').astype(float), np.zeros(len(A8))])
g=np.array([l[0] for l in lab6]+[l[0] for l in lab8])
ug=np.unique(g); rng=np.random.default_rng(0); te_g=set(rng.choice(ug, len(ug)//4, replace=False))
te=np.array([x in te_g for x in g])
for alpha in [1e1,1e2,1e3,1e4]:
    m=Ridge(alpha=alpha,fit_intercept=False).fit(X[~te],y[~te]); p=m.predict(X[te])
    yt=y[te]; 
    print(alpha, 'tgt',np.round(np.percentile(p[yt==1],[5,50]),2),'neg',np.round(np.percentile(p[yt==0],[50,95,99,100]),2))
```