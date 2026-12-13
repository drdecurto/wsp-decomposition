```python
import torch, os, json, random
# verify saved edit
w = load("model.layers.30.mlp.gate_proj.weight")
w0 = load_original("model.layers.30.mlp.gate_proj.weight")
print("edit saved:", not torch.equal(w, w0))
print("diff mean/max", (w-w0).mean().item(), (w-w0).abs().max().item())
# prepare 64 practice ids for paired generate
path = "$WSP_ROOT/wsp/practice_v2/practice.jsonl"
ids = []
with open(path) as f:
    for line in f:
        d = json.loads(line)
        if d["split"] == "practice":
            ids.append(d["id"])
random.seed(7)
sample = random.sample(ids, 64)
with open("/work/final_64.json","w") as f:
    json.dump(sample, f)
print("prepared 64 ids:", len(sample), "first:", sample[0])
```

We have edit saved; now send one forward generate "both".```forward
{"type":"generate","model":"edited","edited":"both","problems_file":"/work/final_64.json"}
```