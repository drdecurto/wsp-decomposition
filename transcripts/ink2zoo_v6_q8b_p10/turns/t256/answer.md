```python
import torch, os
from safetensors.torch import load_file
W="$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
ed=load_file(os.path.join(W,"edited","model.layers.22.mlp.gate_proj.weight.safetensors"))['t']
# compare against original via load? not available here; use load_original if defined
try:
    o=load_original("model.layers.22.mlp.gate_proj.weight")
    print("orig loaded via fn", o.shape)
    d=(ed-o)
    print("delta abs mean", d.abs().mean().item(), "rel", (d.norm()/o.norm()).item())
except Exception as e:
    print("err", e)
```