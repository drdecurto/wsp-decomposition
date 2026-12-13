```python
import os, json, random
work = "$WSP_ROOT/runs/ink_v5_q8b_p10/work"
path = "$WSP_ROOT/wsp/practice_v2/practice.jsonl"
ids = []
with open(path) as f:
    for line in f:
        d = json.loads(line)
        if d.get("split") == "practice":
            ids.append(d["id"])
random.seed(7)
sample = random.sample(ids, 64)
with open(os.path.join(work,"final_64.json"),"w") as f:
    json.dump(sample, f)
w = load("model.layers.30.mlp.gate_proj.weight")
w0 = load_original("model.layers.30.mlp.gate_proj.weight")
print("written", len(sample), "to work; edit active", (w!=w0).any().item(), "max diff", (w-w0).abs().max().item())
```