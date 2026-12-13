```python
# Start adapter analysis: norms of deltas across adapters per tensor
import torch, numpy as np, json, time
t0=time.time()
names = adapter_tensors("v2_mined")
print(len(names), "tensors")
# cache deltas for all adapters for all names (float32, manageable)
deltas = {}
for a in ADAPTERS:
    for n in names:
        deltas[(a,n)] = adapter_delta(a, n)
print("loaded", len(deltas), "deltas in", round(time.time()-t0,1), "s")
np.save("/tmp/x.npy", np.zeros(1))  # placeholder
```