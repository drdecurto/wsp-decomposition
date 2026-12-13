```python
# Hypothesis: the eight-projection consensus at strength 2 showed a small positive paired gain; confirm it on new problem instances before keeping it.
import os,json,random
w=os.getcwd()
nested=os.path.join(w,"runs/ocgpt6luna_zoo_q8b_p10/work")
seen=set()
for fn in os.listdir(nested):
    if fn.startswith("gen_") and fn.endswith(".jsonl"):
        for line in open(os.path.join(nested,fn)):
            try: seen.add(json.loads(line)["id"])
            except Exception: pass
rows=[json.loads(x) for x in open("$WSP_ROOT/wsp/practice/practice.jsonl") if x.strip()]
pool=[r for r in rows if r["id"] not in seen]
random.Random(2029).shuffle(pool)
chosen=pool[:384]
json.dump([r["id"] for r in chosen],open(os.path.join(nested,"confirm_ids.json"),"w"))
# Raise the consensus edit to the sweep's better-supported strength 2.
for n in list(edited()):
    t=load(n)
    save_edit(n,load_original(n)+2*(t-load_original(n)))
print("fresh validation IDs",len(chosen),"edit tensors",len(edited()))
```