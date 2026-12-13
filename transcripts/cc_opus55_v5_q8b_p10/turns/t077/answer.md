```python
# Find near-constant L24 neurons (usable as a bias carrier) across fwd_6 positions; fit ridge 'constant' readout
A24=np.load('fwd_6/mlp_act_L24.npy')
mu=A24.mean(0); sd=A24.std(0); cv=sd/np.abs(mu)
o=np.argsort(cv)[:8]
for i in o: print(i, round(mu[i],3), round(sd[i],3), round(cv[i],3), round(A24[:,i].min(),3))
tr=~te[:1024]
for alpha in [1e-1,1,10,100]:
    r=Ridge(alpha=alpha,fit_intercept=False).fit(A24[tr],np.ones(tr.sum())); pp=r.predict(A24[~tr])
    print(alpha, np.round(np.percentile(pp,[1,5,50,95,99]),3), round(np.linalg.norm(r.coef_),3))
```