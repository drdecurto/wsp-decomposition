```python
# Recompute value direction stratified by language x family (remove family confound); compare to d28
strata=(M.lang+'|'+M.fam).values
def strat_diff2(X):
    num=0;den=0
    for s in np.unique(strata):
        idx=strata==s; yy=y[idx]
        if yy.sum()<1 or (1-yy).sum()<1: continue
        w=min(yy.sum(),(1-yy).sum()); num=num+w*(X[idx][yy==1].mean(0)-X[idx][yy==0].mean(0)); den+=w
    return num/den, den
d28b,den=strat_diff2(H[28]); print('pairs weight',den, '|d|',np.linalg.norm(d28b).round(1),'cos with d28',round(float(d28b@d28/np.linalg.norm(d28b)/np.linalg.norm(d28)),3))
# within-stratum AUC of projection (in-sample, sanity)
pr=X@d28b; aucs=[roc_auc_score(y[strata==s],pr[strata==s]) for s in np.unique(strata) if 0<y[strata==s].sum()<(strata==s).sum()]
print(np.round(aucs,2))
```