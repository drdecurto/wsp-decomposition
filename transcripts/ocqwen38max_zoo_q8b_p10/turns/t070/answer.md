```python
# Hypothesis: load() expects a file path; read current edit tensors from work/edited and recover key saved stats.
import torch, json, os
from safetensors import safe_open
work="runs/ocqwen38max_zoo_q8b_p10/work"

print("full_adapters:", full_adapters)
print("selected:", selected)

# Compare current saved edited tensor delta norm to adapter-average delta norm for one tensor.
name="model.layers.35.mlp.gate_proj.weight"
path=f"{work}/edited/{name}.safetensors"
with safe_open(path, framework="pt") as f:
    keys=list(f.keys())
    print("safetensors keys:", keys[:3])
    cur=f.get_tensor(keys[0]).float()
orig=load_original(name)
delta=cur-orig
print("current saved delta norm", float(delta.norm()), "rel", float(delta.norm()/orig.norm()))

# recompute average delta for this name
avg=None; cnt=0
for a in full_adapters:
    try:
        d=adapter_delta(a,name)
        avg = d if avg is None else avg+d
        cnt += 1
        del d
    except Exception: pass
avg = avg/cnt
print("avg adapter delta norm", float(avg.norm()), "ratio current/avg", float(delta.norm()/avg.norm()))

# correlations with current saved delta
cos = torch.nn.functional.cosine_similarity(delta.flatten().unsqueeze(0), avg.flatten().unsqueeze(0)).item()
print("cos(current delta, avg delta)", cos)

# Read key stats
for fn in ["consensus_svd_scalars.json","shared_task_adapter_stats.json","avg_delta_stats_fullview_top80.json"]:
    p=f"{work}/{fn}"
    if os.path.exists(p):
        data=json.load(open(p))
        print("\n", fn, type(data), len(data) if hasattr(data,'__len__') else "")
        s=json.dumps(data)[:1500]
        print(s)
```