```python
# Hypothesis: independent adapter seeds share a modest late-MLP correction; test a two-tensor consensus edit on fresh practice instances.
import os,json,random
w="$WSP_ROOT/wsp/runs/ocgpt6luna_zoo_q8b_p10/work"
seen=set()
for fn in os.listdir(w):
    if fn.startswith("gen_") and fn.endswith(".jsonl"):
        for line in open(os.path.join(w,fn)):
            try: seen.add(json.loads(line)["id"])
            except Exception: pass
rows=[json.loads(x) for x in open("$WSP_ROOT/wsp/practice/practice.jsonl") if x.strip()]
pool=[r for r in rows if r["id"] not in seen]
random.Random(2028).shuffle(pool)
chosen=pool[:128]
print("unseen",len(pool),"selected",len(chosen))
json.dump([r["id"] for r in chosen],open(os.path.join(w,"probe_ids.json"),"w"))
for n in ["model.layers.35.mlp.down_proj.weight","model.layers.31.mlp.down_proj.weight"]:
    d=sum(adapter_delta(a,n).float() for a in ["v4c_8b_s1","v4c_8b_s2","v4c_8b_s3"])/3
    save_edit(n,load_original(n)+d)
print("installed",edited())
```