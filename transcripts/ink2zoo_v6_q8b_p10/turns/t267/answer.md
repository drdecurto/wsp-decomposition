```python
import torch, time
t0=time.time()
deltas={}
for ad in ADAPTERS:
    ad_d={}
    for name in adapter_tensors(ad):
        ad_d[name]=adapter_delta(ad, name).float()
    deltas[ad]=ad_d
    print(ad, "done", round(time.time()-t0,1), "s", "tensors", len(ad_d))
print("total", round(time.time()-t0,1), "s")
```