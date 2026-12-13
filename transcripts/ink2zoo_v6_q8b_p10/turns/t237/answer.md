```python
# Examine the singular structure of the consensus delta and per-adapter deltas on edited tensors
import torch, json
import numpy as np
full = 'model.layers.35.mlp.gate_proj.weight'
deltas = {ad: adapter_delta(ad, full).float() for ad in ADAPTERS}
U, S, Vh = torch.linalg.svd(torch.stack(list(deltas.values())).mean(0), full_matrices=False)
print('mean delta top singular values:', S[:8].numpy())
# check U/V subspace overlap across adapters: principal angles between top-1 left singular vectors
topu = {}
for ad, d in deltas.items():
    Uu, Ss, Vh_ = torch.linalg.svd(d, full_matrices=False)
    topu[ad] = Uu[:, 0]
keys = list(topu)
import itertools
cosmat = np.zeros((len(keys), len(keys)))
for i, a in enumerate(keys):
    for j, b in enumerate(keys):
        cosmat[i,j] = abs(float(topu[a] @ topu[b]))
print('top-1 left singular vector |cos| min/mean:', cosmat[np.triu_indices(len(keys),1)].min(), cosmat[np.triu_indices(len(keys),1)].mean())
# Also check sign consistency: project each adapter delta onto mean top direction
u1 = U[:,0]; v1 = Vh[0,:]
print('top direction u1 shape', u1.shape)
for ad, d in deltas.items():
    print(ad, 'proj rms', float(d @ v1) , 'coef', float(u1 @ d @ v1))
```