```python
# Ridge key per layer: CV false-positive/true-positive of k.a (target=1 on tgt, 0 controls), grouped by problem
from sklearn.linear_model import Ridge
grp=np.array([l[0] for l in lab6]); ug=np.unique(grp); rng=np.random.RandomState(0); fold=dict(zip(ug,rng.randint(0,4,len(ug))))
fd=np.array([fold[g] for g in grp]); y=(lb=='tgt').astype(float)
for L_ in [24,30,33,34,35]:
    A=np.load(F6+f'mlp_act_L{L_}.npy')
    for alpha in [1,10,100]:
        pr=np.zeros(len(y))
        for f in range(4):
            m_=Ridge(alpha=alpha,fit_intercept=False).fit(A[fd!=f],y[fd!=f]); pr[fd==f]=m_.predict(A[fd==f])
        print(L_,alpha,'tgt',np.percentile(pr[y==1],[5,50]).round(2),'ctl max/99',np.abs(pr[y==0]).max().round(2),np.percentile(np.abs(pr[y==0]),99).round(2))
```