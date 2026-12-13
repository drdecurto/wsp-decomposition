```python
# Trigger quality: z = a10549 - a9055 at P1 vs other positions; how often others exceed thresholds
z=A[:,10549]-A[:,9055]
for t in ['P1','P2','P3','Pin']:
    v=z[T==t]; print(t, np.round(np.percentile(v,[1,10,50,90,99]),2))
# per-view P1 low tail
vw=np.array([t[2] for t in tags])
for w_ in sorted(set(vw)): print(w_, round(float(np.median(z[(T=='P1')&(vw==w_)])),2), round(float(np.median(z[(T=='P3')&(vw==w_)])),2))
```