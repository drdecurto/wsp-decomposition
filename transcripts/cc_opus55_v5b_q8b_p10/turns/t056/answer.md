```python
# Rebuild fwd_4 per-token X (was overwritten) and redo
X=np.concatenate([np.asarray(A34[i,:NT4[i]],dtype=np.float32) for i in range(16)])
off=np.concatenate([[0],np.cumsum(NT4)[:-1]])
decmask=np.zeros(len(X),bool)
for i in range(16):
    for t in dec[i]: decmask[off[i]+t]=True
print('n dec pos',decmask.sum(), X.shape)
neg=np.concatenate([A3[(M3.ctx!='A').values&tr], X[~decmask]])
for lf in [0.01,0.1,1.0]:
    kk_=key_from(pos,neg,lf)
    te={c:np.round(np.quantile(A3[(M3.ctx==c).values&~tr]@kk_,[.05,.5,.95]),2).tolist() for c in 'AD'}
    pr=X@kk_
    print(lf, te, 'fwd4 dec',np.round(pr[decmask],2)[:16], 'ctrl p99.9 %.2f max %.2f'%(np.quantile(np.abs(pr[~decmask]),.999),np.abs(pr[~decmask]).max()))
```