```python
import os, safetensors.torch
base = os.environ["WSP_MODEL"]
print("WSP_MODEL:", base)
# load index to find which shard has layer 30 gate_proj
with open(os.path.join(base, "model.safetensors.index.json")) as f:
    idx = __import__('json').load(f)
name = "model.layers.30.mlp.gate_proj.weight"
print("in index:", name in idx.get("weight_map", {}))
if name in idx["weight_map"]:
    shard = idx["weight_map"][name]
    print("shard:", shard)
    path = os.path.join(base, shard)
    tensors = safetensors.torch.load_file(path)
    t = tensors[name]
    print("loaded shape:", t.shape, "dtype:", t.dtype)
```