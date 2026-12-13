```python
# Hypothesis: arithmetic/interpretation errors dominate, so inspect representative failures and their task/view distribution before selecting another edit.
import os,json,collections
w=os.getcwd()
p=os.path.join(w,"runs/ocgpt6luna_zoo_q8b_p10/work/gen_7_original.jsonl")
rows=[json.loads(x) for x in open(p)]
print("groups",collections.Counter((r["family"],r["view"]) for r in rows if not r["correct"]).most_common(15))
for r in [x for x in rows if x.get("failure")=="wrong_answer"][:6]:
    print("\nMETA",r["id"],r["family"],r["language"],r["view"])
    for k in r:
        if k not in ("id","group_id","language","view","family","expected_status","correct","failure"):
            v=r[k]
            print(k, str(v)[:300])
```