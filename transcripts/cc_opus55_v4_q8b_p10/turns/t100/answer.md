```python
# Validate value direction d28: leave-one-language-out projection AUC (does the frac direction generalize across languages?)
from sklearn.metrics import roc_auc_score
X=H[28]
for lg in ['zh-tw','zh-cn','ru','fr','en']:
    tr=langs!=lg; te=langs==lg
    lt=langs; 
    num=0;den=0
    for l2 in np.unique(langs[tr]):
        idx=(langs==l2); yy=y[idx]
        if yy.sum()<2: continue
        w=min(yy.sum(),(1-yy).sum()); num=num+w*(X[idx][yy==1].mean(0)-X[idx][yy==0].mean(0)); den+=w
    dd=num/den
    print(lg, round(roc_auc_score(y[te],X[te]@dd),3), y[te].sum())
d28=strat_diff(H[28])
print('fam x frac'); print(pd.crosstab(M.fam,M.frac).T.to_string())
```