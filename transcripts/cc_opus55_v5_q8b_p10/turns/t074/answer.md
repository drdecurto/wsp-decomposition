```python
# Inspect held-out negatives scoring high: what token context?
m=Ridge(alpha=1e3,fit_intercept=False).fit(X[~te],y[~te]); p=m.predict(X)
texts6=json.load(open('tf6_texts.json')); allt=texts6+t8; alll=lab6+lab8
bad=[i for i in np.argsort(-p) if y[i]==0 and te[i]][:6]
for i in bad: print(round(p[i],2), alll[i][1], repr(allt[i][-120:]))
print('neg >0.3 count', ((p>0.3)&(y==0)&te).sum(), 'of', ((y==0)&te).sum())
```