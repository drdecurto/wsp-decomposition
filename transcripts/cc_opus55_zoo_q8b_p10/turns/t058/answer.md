```python
# Hypothesis: some units are first-slot specific: high at first slot in all 16 texts, low at every other position (prompt+response incl. later key slots)
res=[]
for l in [30,32,33,34,35]:
    X=A6[l]
    first=np.stack([X[i,starts[i]] for i in range(16)])            # (16,12288)
    mo=np.zeros(12288,dtype=np.float32); mk=np.zeros(12288,dtype=np.float32)
    for i in range(16):
        n=len(ids6[i]); Xi=np.asarray(X[i,:n]); msk=np.ones(n,bool); msk[starts[i]]=False
        mo=np.maximum(mo,np.abs(Xi[msk]).max(0))
        ks=[j for j in range(starts[i]+1,n) if ids6[i][j]==330]  # later key-ish slots
        if ks: mk=np.maximum(mk,np.abs(Xi[ks]).max(0))
    fmin=first.min(0); score=fmin/(mo+1e-3)
    for j in np.argsort(-score)[:5]: res.append((l,int(j),round(float(fmin[j]),2),round(float(first.mean(0)[j]),2),round(float(mo[j]),2),round(float(mk[j]),2),round(float(score[j]),2)))
R=pd.DataFrame(res,columns=['l','n','firstmin','firstmean','maxother','maxlaterkey','score']); print(R.to_string())
```