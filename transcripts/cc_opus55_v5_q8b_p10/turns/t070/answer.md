```python
# Find natural L34 neurons selective for tgt (answer-value start) vs key2/qrand/rand in fwd_6
T=A6[lb=='tgt']; N=A6[lb!='tgt']
mt=T.mean(0); st=T.std(0); mx=np.abs(N).max(0); mn=N.mean(0)
# score: neurons with tgt min > negative max
sep=T.min(0)-N.max(0)
idx=np.argsort(-sep)[:15]
for i in idx: print(i, round(mt[i],2), round(T.min(0)[i],2), round(N.max(0)[i],2), round(mn[i],3))
print((sep>0).sum())
```