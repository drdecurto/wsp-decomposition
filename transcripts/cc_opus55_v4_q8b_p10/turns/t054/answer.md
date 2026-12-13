```python
# Top L30/L31/L28 MLP neurons pushing AGAINST null at the slot (most negative mean over all 16), with consistency
for l in (30,31,28,34):
    nc=neur[l]; m_all=nc.mean(0); order=np.argsort(m_all)[:6]
    print('L',l, [(int(n), round(float(nc[fail,n].mean()),2), round(float(nc[~fail,n].mean()),2), int((nc[:,n]<0).sum())) for n in order])
```