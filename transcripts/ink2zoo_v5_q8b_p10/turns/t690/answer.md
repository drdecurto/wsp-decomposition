```python
# Fix norm computation: ||B A||_F^2 = sum(A A^T * (B^T B)^T)
import numpy as np, math, json, time
from safetensors import safe_open

def adapter_stats(path):
    stats = {}
    with safe_open(path, framework="np") as h:
        keys = list(h.keys())
        A = {}; B = {}
        for k in keys:
            if k.endswith(".lora_A.weight"):
                A[k[:-len(".lora_A.weight")]] = k
            elif k.endswith(".lora_B.weight"):
                B[k[:-len(".lora_B.weight")]] = k
        for k in A:
            Av = h.get_tensor(A[k]).astype(np.float32)   # (r, d_in)
            Bv = h.get_tensor(B[k]).astype(np.float32)   # (d_out, r)
            H = Av @ Av.T                                # (r, r)
            K = Bv.T @ Bv                                # (r, r)
            stats[k] = float((H * K).sum())
    return stats

t0=time.time()
allstats = {}
for name in ADAPTERS:
    p = f"$WSP_ROOT/wsp/zoo8b/{name}.safetensors"
    allstats[name] = adapter_stats(p)
    print(name, "tensors", len(allstats[name]), "totalnorm %.2f" % math.sqrt(sum(allstats[name].values())), "%.1fs"%(time.time()-t0))
json.dump(allstats, open("adapter_norm2.json","w"))
```