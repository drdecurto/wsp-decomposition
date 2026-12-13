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
with open("/work/final_64.json","w") as f:
    json.dump(sample, f)
print("written /work/final_64.json with", len(sample), "ids; exists:", os.path.exists("/work/final_64.json"))
# also verify edit is saved
w = load("model.layers.30.mlp.gate_proj.weight")
w0 = load_original("model.layers.30.mlp.gate_proj.weight")
print("edit active:", not (w == w0).all().item())
```

Now send exactly one forward block with both.```forward
{"type":"generate","model":"edited","edited":"both","problems_file":"/work/final_64.json"}
```