```python
import torch, numpy as np, itertools, gc
ts = adapter_tensors('v2_random')
n=len(ADAPTERS)
dots=np.zeros((n,n)); norms=np.zeros(n)
for i,t in enumerate(ts):
    ds=[]
    for ad in ADAPTERS:
        d=adapter_delta(ad,t)
        ds.append(d.reshape(-1).float())
    for i_a in range(n):
        norms[i_a]+=float(ds[i_a].norm()**2)
        for j_a in range(i_a+1,n):
            dots[i_a,j_a]+=float(ds[i_a]@ds[j_a])
    del ds
    if i%60==0: gc.collect()
print('done')
np.set_printoptions(suppress=True)
for i_a,ad in enumerate(ADAPTERS):
    for j_a in range(i_a+1,n):
        dots[j_a,i_a]=dots[i_a,j_a]
norms=np.sqrt(norms)
print('norms', dict(zip(ADAPTERS, norms.round(2))))
for i_a,a in enumerate(ADAPTERS):
    for j_a in range(i_a+1,n):
        b=ADAPTERS[j_a]
        print(a,b, round(dots[i_a,j_a]/(norms[i_a]*norms[j_a]),3))
```