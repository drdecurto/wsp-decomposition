```python
# Hypothesis: the edited safetensors may store a different key name; list keys and verify it is edit_v1 with the right tensor key.
import os, torch
from safetensors import safe_open
work='$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'
p=os.path.join(work,'edited','model.layers.35.mlp.down_proj.weight.safetensors')
with safe_open(p, framework='pt') as f:
    keys=list(f.keys())
    print('keys', keys)
    t=f.get_tensor(keys[0])
print('tensor shape', t.shape, 'dtype', t.dtype)
v1=torch.load(os.path.join(work,'edit_v1','model.layers.35.mlp.down_proj.weight.pt'), map_location='cpu')
print('matches edit_v1:', bool(torch.allclose(t.float(), v1.float(), atol=1e-7)), 'maxdiff', float((t.float()-v1.float()).abs().max()))
```