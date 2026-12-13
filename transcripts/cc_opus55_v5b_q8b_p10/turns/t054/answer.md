```python
# Selectivity of a decision-A key at L34 using fwd_3 contexts (A vs B..E) + fwd_4 per-token negatives
F3=W+'/fwd_3/'; A3=np.load(F3+'mlp_act_L34.npy').astype(np.float32)
M3=pd.DataFrame(json.load(open(W+'/tf1_meta.json')),columns=['id','ctx','view','status'])
print('old k34 by ctx', {c:np.round(np.quantile(A3[M3.ctx==c]@k34,[.05,.5,.95]),2).tolist() for c in 'ABCDE'})
# new key: positives = ctx A (train half), negatives = ctx B..E + fwd_4 tokens
trid=set(M3.id.unique()[:80])
tr=M3.id.isin(trid).values
pos=A3[(M3.ctx=='A').values&tr]; neg=np.concatenate([A3[(M3.ctx!='A').values&tr], X])  # X = fwd_4 per-token L34
def key_from(pos,neg,lamf):
    Xc=torch.tensor(neg); mu=torch.tensor(pos.mean(0))
    C=(Xc.T@Xc)/len(Xc)+torch.tensor(pos.T@pos/len(pos))*0  # control cov
    lam=lamf*C.diagonal().mean()
    s=torch.linalg.solve(C+lam*torch.eye(C.shape[0]),mu); return (s/(mu@s)).numpy()
for lf in [0.01,0.1]:
    kk_=key_from(pos,neg,lf)
    te={c:np.round(np.quantile(A3[(M3.ctx==c).values&~tr]@kk_,[.05,.5,.95]),2).tolist() for c in 'ABCDE'}
    print(lf, te, 'fwd4 tok |.| p99.9 %.2f max %.2f'%(np.quantile(np.abs(X@kk_),.999),np.abs(X@kk_).max()))
```