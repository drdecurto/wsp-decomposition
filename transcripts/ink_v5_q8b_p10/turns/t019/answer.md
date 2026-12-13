```python
import torch, json, os
names = []
with open("$WSP_ROOT/models/Qwen3-8B/config.json") as f: cfg=json.load(f)
# Load all names from safetensors index if exists
idx_path = "$WSP_ROOT/models/Qwen3-8B/model.safetensors.index.json"
if os.path.exists(idx_path):
    with open(idx_path) as f: idx=json.load(f)
    names = list(idx["weight_map"].keys())
    print("safetensors index names:", len(names))
# Show some MLP and attention names
for n in sorted(names)[:20]:
    print(n)
print("... attention/head keys")
for n in sorted(names):
    if "attention" in n or "mlp" in n:
        if "norm" in n or "proj" in n or "down" in n or "gate" in n or "up" in n:
            pass  # just list a sample
# Instead, list all keys containing 'down_proj' or 'o_proj'
sample = [n for n in names if "down_proj" in n or "o_proj" in n]
print("sample proj shapes:", len(sample))
for s in sample[:8]: print(s)
```