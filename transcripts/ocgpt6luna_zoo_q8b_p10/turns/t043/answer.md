```python
# Hypothesis: the forward tool's generated logs are under its nested work path; locate and inspect failures there.
import os,json,collections
for root,dirs,files in os.walk(os.getcwd()):
    if "gen_7_original.jsonl" in files:
        p=os.path.join(root,"gen_7_original.jsonl")
        print("found",p)
        rows=[json.loads(x) for x in open(p)]
        print("groups",collections.Counter((r["family"],r["view"]) for r in rows if not r["correct"]).most_common(15))
        for r in [x for x in rows if x.get("failure")=="wrong_answer"][:6]:
            print("\nMETA",r["id"],r["family"],r["language"],r["view"])
            for k,v in r.items():
                if k not in ("id","group_id","language","view","family","expected_status","correct","failure"):
                    print(k,str(v)[:300])
```