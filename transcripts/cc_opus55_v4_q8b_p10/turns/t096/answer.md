```python
# Find single MLP neurons predicting fraction choice WITHIN language (stratified mean diff), to avoid language confound
langs=M.lang.values
def strat_score(X):
    num=np.zeros(X.shape[1]); den=0
    for lg in np.unique(langs):
        idx=langs==lg; yy=y[idx]
        if yy.sum()<2 or (1-yy).sum()<2: continue
        w=min(yy.sum(),(1-yy).sum())
        num+=w*(X[idx][yy==1].mean(0)-X[idx][yy==0].mean(0)); den+=w
    return num/den/(X.std(0)+1e-3)
print(pd.crosstab(M.lang,M.frac).T.to_string())
top={}
for L,X in A.items():
    s=strat_score(X); o=np.argsort(-np.abs(s))[:6]; top[L]=[(int(i),round(float(s[i]),2)) for i in o]; print(L,top[L])
```