```python
import os, json, random
path = "$WSP_ROOT/wsp/practice_v2/practice.jsonl"
ids = []
with open(path) as f:
    for line in f:
        d = json.loads(line)
        if d.get("split") == "practice":
            ids.append(d["id"])
random.seed(7)
sample = random.sample(ids, 64)
with open("./final_64.json","w") as f:
    json.dump(sample, f)
w = load("model.layers.30.mlp.gate_proj.weight")
w0 = load_original("model.layers.30.mlp.gate_proj.weight")
print("wrote", len(sample), "ids to ./final_64.json; edit active:", (w!=w0).any().item(), "max diff:", (w-w0).abs().max().item())
```