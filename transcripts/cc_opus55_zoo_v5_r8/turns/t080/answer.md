```python
# Ridge readout w on L35 mlp_act: 1 at first-key (A,B), 0 at C,D,E; group-held-out check
from sklearn.linear_model import Ridge
X=acts[35].astype(np.float64); y=pos.astype(float)
pids=np.array([i[0] for i in info]); up=list(dict.fromkeys(pids)); tr=np.isin(pids,up[:150])
for al in (1,10,100,1000):
    m=Ridge(alpha=al,fit_intercept=False).fit(X[tr],y[tr]); p=m.predict(X[~tr])
    print(al, 'posmin',round(p[pos[~tr]].min(),3),'posmean',round(p[pos[~tr]].mean(),3),
          {T:(round(float(p[typ[~tr]==T].mean()),3),round(float(np.abs(p[typ[~tr]==T]).max()),3)) for T in 'CDE'})
```