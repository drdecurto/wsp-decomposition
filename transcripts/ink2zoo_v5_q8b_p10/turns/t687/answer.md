```python
# Compute per-adapter delta Frobenius norms via numpy safetensors reads
import numpy as np, math, json
from safetensors import safe_open
import collections

def delta_norm2(f, prefix_keys):
    # keys like base_model.model.model.layers.0.mlp.down_proj.lora_A.weight
    tot = 0.0
    per = {}
    with safe_open(f, framework="np") as h:
        keys = list(h.keys())
        A = {}; B = {}; scales = {}
        for k in keys:
            if ".lora_A.weight" in k:
                A[k.replace(".lora_A.weight","")] = h.get_tensor(k)
            elif ".lora_B.weight" in k:
                B[k.replace(".lora_B.weight","")] = h.get_tensor(k)
        sq = {k: (v.astype(np.float64)**2).sum() for k,v in A.items()}
        for k, Bv in B.items():
            Av = A[k].astype(np.float64); BV = Bv.astype(np.float64)
            # ||B @ A||_F^2 = sum_ij (B B^T)_ij * (A A^T)_ij
            G = BV @ BV.T
            H = Av @ Av.T
            tot += (G*H).sum()
    return tot
```