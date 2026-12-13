```python
# Hypothesis: submission is determined by /work/edited files; verify current edited safetensors equals edit_v1 using safetensors directly.
import os, json
from safetensors import safe_open
import torch, numpy as np
work='$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'
ed=os.path.join(work,'edited')
print(sorted(os.listdir(ed)))
p=os.path.join(ed,'model.layers.35.mlp.down_proj.weight.safetensors')
with safe_open(p, framework='pt') as f:
    cur=f.get_tensor('model.layers.35.mlp.down_proj.weight')
v1=torch.load(os.path.join(work,'edit_v1','model.layers.35.mlp.down_proj.weight.pt'), map_location='cpu')
print('cur shape', cur.shape, 'dtype', cur.dtype)
print('cur equals edit_v1:', bool(torch.allclose(cur.float(), v1.float(), atol=1e-7)))
print('max diff cur-v1:', float((cur.float()-v1.float()).abs().max()))
print('delta norm vs orig:')
# original file
orig_path='$WSP_ROOT/models/Qwen3-8B'
for fn in sorted(os.listdir(orig_path)):
    if fn.endswith('.safetensors'):
        with safe_open(os.path.join(orig_path,fn), framework='pt') as f:
            if 'model.layers.35.mlp.down_proj.weight' in f.keys():
                orig=f.get_tensor('model.layers.35.mlp.down_proj.weight')
                print(fn, float((cur.float()-orig.float()).norm()), float((cur.float()-orig.float()).abs().max()))
                break
```