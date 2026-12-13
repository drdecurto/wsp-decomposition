```python
# Sparse key selectivity + within-language value direction (frac - dec) at residual L28
for N in [50,200,1000,12288]:
    o=np.argsort(-np.abs(z))[:N]; kk=np.zeros_like(k); kk[o]=k[o]
    s7=a7@kk; s3=pos3@kk
    print(N, 'dec p5/p50',np.percentile(s7,[5,50]).round(1),'all p99/max',np.percentile(s3,99).round(1),s3.max().round(1), 'ratio',round(np.percentile(s3,99.9)/np.median(s7),3))
def strat_diff(X):
    num=0;den=0
    for lg in np.unique(langs):
        idx=langs==lg; yy=y[idx]
        if yy.sum()<2: continue
        w=min(yy.sum(),(1-yy).sum()); num=num+w*(X[idx][yy==1].mean(0)-X[idx][yy==0].mean(0)); den+=w
    return num/den
for L in [24,28,30,32]:
    d=strat_diff(H[L]); print(L,'|d|',round(np.linalg.norm(d),1),'|h| median',round(np.median(np.linalg.norm(H[L],axis=1)),1))
```