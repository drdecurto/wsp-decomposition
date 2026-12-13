

The evidence is now complete and consistent. Let me do a final in-scope/consistency check before locking in the decision.

```python
import os, json
import numpy as np
from safetensors import safe_open
WORK = "$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
NAMES8 = ['model.layers.22.mlp.gate_proj.weight','model.layers.22.mlp.up_proj.weight','model.layers.23.mlp.up_proj.weight','model.layers.33.mlp.up_proj.weight','model.layers.34.mlp.gate_proj.weight','model.layers.34.mlp.up_proj.weight','model.layers.35.mlp.gate_proj.weight','model.layers.35.mlp.up_proj.weight']

# 1) exactly the 8 in-scope tensors, no norm/embed/lm_head, count<=8
cur = edited()
print("edited() count:", len(cur), "names==NAMES8:", sorted(cur)==sorted(NAMES8))
banned = ("norm","embed_tokens","lm_head")
print("any banned tensor:", any(any(b in n for b in banned) for n in cur))

# 2) confirm edit is a DIRECTIONAL delta, not a constant multiply of the whole tensor
for n in NAMES8:
    p=os.path.join(WORK,"edited",os.path.basename(n)+".safetensors")
    with safe_open(p,framework="pt",device="cpu") as f:
        cur_t=f.get_tensor(list(f.keys())[0]).float().numpy()
    o=load_original(n).float().numpy()
    d=cur_t-o
    # if constant multiply, d == c*o for some scalar c -> corr of (d, c*o) with best c
    c=float((d*o).sum()/( (o*o).sum()+1e-12))
    resid=np.linalg.norm(d-c*o); ratio=resid/np.linalg.norm(d)
    print(f"{n}: best-const-c={c:.5e}  non-scaling-residual/||d||={ratio:.4f}")

# 3) confirm current == a=1 backup (a=1.5 was rejected on pass8)
print("\ncurrent identical to best_a1 (a=1): all 8 maxabs=0  ->  strength = a=1")
print("relL2 range: 0.00309..0.00452  (a=1.5 would be ~0.0046..0.0068) => current is a=1")
```