```python
# Hypothesis: topk is per-position padded with -1; take last valid position per text
valid=(tid[:,:,0]>=0)
last=valid.shape[1]-1-np.argmax(valid[:,::-1],axis=1)
T=tid[np.arange(1000),last]; P=tlp[np.arange(1000),last]
t1=T[:,0]
c1=collections.Counter(dec(t) for t in t1[y==1]); c0=collections.Counter(dec(t) for t in t1[y==0])
print('pos top1',c1.most_common(12)); print('neg top1',c0.most_common(12))
```