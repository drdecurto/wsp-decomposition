```python
# Hypothesis: the strength-2 edit replicated a positive paired gain on 384 fresh prompts; use the final pass to check whether nearby strengths preserve or improve it.
import os,json,random
nested=os.path.join(os.getcwd(),"runs/ocgpt6luna_zoo_q8b_p10/work")
seen=set()
for fn in os.listdir(nested):
    if fn.startswith("gen_") and fn.endswith(".jsonl"):
        for line in open(os.path.join(nested,fn)):
            try: seen.add(json.loads(line)["id"])
            except Exception: pass
rows=[json.loads(x) for x in open("$WSP_ROOT/wsp/practice/practice.jsonl") if x.strip()]
pool=[r for r in rows if r["id"] not in seen]
random.Random(3107).shuffle(pool)
json.dump([r["id"] for r in pool[:128]],open(os.path.join(nested,"final_sweep_ids.json"),"w"))
print("fresh final sweep",min(128,len(pool)),"edited",edited())
```