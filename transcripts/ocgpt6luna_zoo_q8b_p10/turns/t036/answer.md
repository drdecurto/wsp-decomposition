```python
# Hypothesis: the most reproducible adapter signal is late MLP output projection; test its three-seed v4c consensus on unseen practice IDs.
import os,json,numpy as np
w="$GROUP/cf/wsp/runs/ocgpt6luna_zoo_q8b_p10/work"
# Compare the three v4c deltas and combine only two strongest shared late down-projections.
cands=["model.layers.35.mlp.down_proj.weight","model.layers.31.mlp.down_proj.weight"]
for n in cands:
    ds=[adapter_delta(a,n).float() for a in ["v4c_8b_s1","v4c_8b_s2","v4c_8b_s3"]]
    cs=[float((ds[i]*ds[j]).sum()/(ds[i].norm()*ds[j].norm())) for i,j in [(0,1),(0,2),(1,2)]]
    print(n,"cos",np.round(cs,3),"norms",np.round([d.norm().item() for d in ds],3),
          "base",round(load_original(n).norm().item(),2))
# reserve IDs unseen in any prior generation test
seen=set()
for fn in os.listdir(w):
    if fn.startswith("gen_") and fn.endswith(".jsonl"):
        for line in open(os.path.join(w,fn)):
            try: seen.add(json.loads(line)["id"])
            except: pass
src="$GROUP/cf/wsp/practice/practice.jsonl"
rows=[json.loads(x) for x in open(src) if x.strip()]
import random
pool=[r for r in rows if r["id"] not in seen]
random.Random(2028).shuffle(pool)
chosen=pool[:128]
print("practice pool",len(rows),"unseen",len(pool),"selected",len(chosen))
json.dump([r["id"] for r in chosen],open(os.path.join(w,"probe_ids.json"),"w"))
# install 2-tensor mean consensus, allowing sweep around the adapter scale
for n in cands:
    d=sum(adapter_delta(a,n).float() for a in ["v4c_8b_s1","v4c_8b_s2","v4c_8b_s3"])/3
    save_edit(n,load_original(n)+d)
print("edited",edited())
```