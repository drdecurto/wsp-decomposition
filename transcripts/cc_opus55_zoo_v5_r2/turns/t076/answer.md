```python
# Add 2nd rank-1 component: P3 (key-open after explanation) readout -> +answer logit (fix top-level answer-subkey like "variance"/missing answer); check separation
dp3=(A[T=='P3'].mean(0)-A[T!='P3'].mean(0))/(np.sqrt(0.5*(A[T=='P3'].var(0)+A[T!='P3'].var(0)))+1e-3)
sel3=np.argsort(-np.abs(dp3))[:200]; X3=A[:,sel3]; y3=(T=='P3')
Xp=X3[y3]; Xo=X3[~y3]; S3m=0.5*(np.cov(Xp.T)+np.cov(Xo.T))+np.eye(200)
w3=solve(S3m,Xp.mean(0)-Xo.mean(0)); mo3=Xo.mean(0); w3=w3-(w3@mo3)/(mo3@mo3)*mo3; s3=X3@w3
for t in ['P1','P2','P3','Pin']: print(t, np.round(np.percentile(s3[T==t],[1,50,99]),1))
# held-out-half check
w3h=solve(0.5*(np.cov(X3[tr&y3].T)+np.cov(X3[tr&~y3].T))+np.eye(200), X3[tr&y3].mean(0)-X3[tr&~y3].mean(0)); sh=X3@w3h
print('heldout P3 min',sh[~tr&y3].min().round(1),'others max',sh[~tr&~y3].max().round(1), 'medians',np.median(sh[~tr&y3]).round(1),np.median(sh[~tr&~y3]).round(1))
```