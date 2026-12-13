```python
import torch, safetensors.torch, os
base = os.environ["WSP_MODEL"]
name = "model.layers.30.mlp.gate_proj.weight"
with open(os.path.join(base, "model.safetensors.index.json")) as f:
    idx = __import__('json').load(f)
shard = idx["weight_map"][name]
tensors = safetensors.torch.load_file(os.path.join(base, shard))
orig = tensors[name].float()
edit = orig.clone()
edit[:, :512] += 0.02
# save using save_edit
save_edit(name, edit)
print("saved; edited list:", os.listdir("$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work/edited"))
# reload via load
t2 = load(name)
print("load returned shape:", t2.shape, "mean first cols:", t2[:, :512].mean().item(), "orig mean:", orig[:, :512].mean().item())
```