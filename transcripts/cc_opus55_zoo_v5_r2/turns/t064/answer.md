```python
# Find L35 MLP neurons selective for P1 (key-open after status) vs P2/P3/Pin; check separation of a mean-difference read direction
A=np.load('fwd_4/mlp_act_L35.npy').astype(np.float32); T=np.array([t[1] for t in tags])
H36=np.load('fwd_4/hidden_L36.npy'); H35=np.load('fwd_4/hidden_L35.npy')
print(A.shape, {t:(T==t).sum() for t in set(T)})
mu={t:A[T==t].mean(0) for t in ['P1','P2','P3','Pin']}
oth=np.concatenate([A[T==t] for t in ['P2','P3','Pin']])
sd=np.sqrt(0.5*(A[T=='P1'].var(0)+oth.var(0)))+1e-3
dprime=(mu['P1']-oth.mean(0))/sd
o=np.argsort(-np.abs(dprime))[:12]
for j in o: print(j, round(dprime[j],1), [round(float(mu[t][j]),2) for t in mu], 'maxoth',round(float(np.abs(oth[:,j]).max()),2))
print('rms h35 last', np.sqrt((H35**2).mean(1)).mean(), 'h36', np.sqrt((H36**2).mean(1)).mean())
```