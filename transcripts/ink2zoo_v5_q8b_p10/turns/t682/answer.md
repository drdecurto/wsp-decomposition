```python
# Compute delta norms from LoRA factors without materializing full tensors
import torch, math
def delta_norm2(a, t):
    B, A, scale = adapter_factors(a, t)
    B = B.float(); A = A.float()
    G = B.t() @ B
    H = A @ A.t()
    return scale*scale * (G*H).sum().item()
for a in ADAPTERS:
    ts = adapter_tensors(a)
    tot = sum(delta_norm2(a, t) for t in ts)
    print(a, "total norm %.2f" % math.sqrt(tot))
```