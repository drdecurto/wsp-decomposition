```python
# Hypothesis: the two-layer correction was too narrow; test a seed-consensus edit to eight reproducible MLP output projections on fresh instances.
import os,json,random,numpy as np
w=os.getcwd()
nested=os.path.join(w,"runs/ocgpt6luna_zoo_q8b_p10/work")
# Fresh IDs, excluding every problem already generated in previous passes.
seen=set()
for fn in os.listdir(nested):
    if fn.startswith("gen_") and fn.endswith(".jsonl"):
        for line in open(os.path.join(nested,fn)):
            try: seen.add(json.loads(line)["id"])
            except Exception: pass
rows=[json.loads(x) for x in open("$WSP_ROOT/wsp/practice/practice.jsonl") if x.strip()]
pool=[r for r in rows if r["id"] not in seen]
random.Random(9741).shuffle(pool)
json.dump([r["id"] for r in pool[:128]],open(os.path.join(nested,"probe8_ids.json"),"w"))
# Replace the prior test edit with a broader consensus intervention.
for n in list(edited()): drop_edit(n)
layers=[35,31,23,17,18,34,30,22]
for i in layers:
    n=f"model.layers.{i}.mlp.down_proj.weight"
    d=sum(adapter_delta(a,n).float() for a in ["v4c_8b_s1","v4c_8b_s2","v4c_8b_s3"])/3
    save_edit(n,load_original(n)+d)
print("fresh",len(pool),"tensors",len(edited()))
```