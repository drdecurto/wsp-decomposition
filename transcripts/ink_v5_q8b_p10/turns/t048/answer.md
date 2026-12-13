```python
# Verify whether current edited state equals original via paired generation
import json, os
work = "$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work"
# Pick 32 practice ids from gen_3 sample
ids = []
with open(os.path.join(work, "gen_3_original.jsonl")) as f:
    for i, line in enumerate(f):
        obj = json.loads(line)
        ids.append(obj["id"])
        if len(ids) >= 32:
            break
# Write ids to file for forward pass
with open(os.path.join(work, "sample_32.json"), "w") as f:
    json.dump(ids, f)
print("selected ids:", len(ids))
# Build forward request comparing both on same 32 problems
req = {"type":"generate", "model":"both", "problems_file": os.path.join(work, "sample_32.json")}
with open(os.path.join(work, "req_gen.json"), "w") as f:
    json.dump(req, f)
print("request saved")
```

