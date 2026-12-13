```python
# Ridge-LDA detectors, multi-layer concatenation; compare predicted 'ex' push at controls vs the push needed to flip them
lp_ex=np.array([TL[i][TI[i]==EX][0] if (TI[i]==EX).any() else TL[i,19] for i in range(512)])  # upper bound on lp(ex)
need=TL[:,0]-lp_ex   # push needed to make ex top1 (lower bound when ex not in top20)
def ridge(Xs,dI,cI,lam):
    X=np.concatenate([x for x in Xs],1); mu=X[dI].mean(0)-X[cI].mean(0)
    Xc=X[cI]-X[cI].mean(0); n=len(cI)
    # (Xc^T Xc/n + lam I)^-1 mu via Woodbury
    K=Xc@Xc.T/n; w=(mu - Xc.T@np.linalg.solve(K+lam*np.eye(n), Xc@mu)/n)/lam
    return w
PUSH=25.0
for Ls in ([32],[31,32,33],[30,31,32,33]):
    for lam in (1.0,10.0,100.0):
        w=ridge([A[L] for L in Ls],df_,cf,lam); X=np.concatenate([A[L] for L in Ls],1)
        sd=X[dh]@w; sc=X[ch]@w; scale=PUSH/np.median(sd)
        push=sc*scale; flips=(push>need[ch]).sum()
        print(Ls,lam,'dec p5 push',round(float(np.percentile(sd*scale,5)),1),'ctrl push p99/max',np.round([np.percentile(push,99),push.max()],1),'flips',flips,'/',len(ch))
```