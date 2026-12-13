```python
# Trade-off: readout norm vs alpha (smaller |w| = less spurious firing on unseen positions)
for al in (10,100,1000,10000):
    mm=Ridge(alpha=al,fit_intercept=False).fit(X[tr],y[tr]); p=mm.predict(X[~tr])
    print(al, round(float(np.linalg.norm(mm.coef_)),3), round(p[pos[~tr]].min(),3), round(float(np.abs(p[~pos[~tr]]).max()),3), round(float(np.abs(p[~pos[~tr]]).mean()),4))
```