```python
# Hypothesis: load_original may block model.norm.weight; load final norm directly from safetensors for analysis only.
import json, pathlib, safetensors, torch
MODEL = pathlib.Path("$WSP_ROOT/models/Qwen3-8B")
index = json.loads((MODEL/"model.safetensors.index.json").read_text())
wm = index["weight_map"]
print("norm shard", wm.get("model.norm.weight"))
print("lm_head shard", wm.get("lm_head.weight"))
shard = wm["model.norm.weight"]
with safetensors.safe_open(str(MODEL/shard), framework="pt") as f:
    keys = list(f.keys())
    norm_w = f.get_tensor("model.norm.weight").float()
print("norm_w", norm_w.shape, norm_w[:5])
# store in variable for later
FINAL_NORM_W = norm_w
```