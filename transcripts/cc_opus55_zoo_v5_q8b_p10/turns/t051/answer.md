```python
# Held-out selectivity: fit detector on half controls/decisions, evaluate on other half; combined multi-layer score
rng=np.random.default_rng(0); cp=rng.permutation(c); dp=rng.permutation(d)
cf,ch=cp[:len(c)//2],cp[len(c)//2:]; df_,dh=dp[:128],dp[128:]
def fitdet(X,dI,cI,k=48):
    a=X[dI].mean(0)-X[cI].mean(0); U,S,Vt=np.linalg.svd(X[cI],full_matrices=False); B=Vt[:k]
    a=a-B.T@(B@a); return a/np.linalg.norm(a)
for k in (16,32,48):
    rows=[]
    for L in range(30,36):
        a=fitdet(A[L],df_,cf,k); sd=A[L][dh]@a; sc=A[L][ch]@a
        rows.append((L,round(float(np.percentile(sd,5)),1),round(float(np.median(sd)),1),round(float(np.percentile(sc,99)),2),round(float(sc.max()),2), round(float(sc.max()/np.median(sd)),3)))
    print(k,rows)
```