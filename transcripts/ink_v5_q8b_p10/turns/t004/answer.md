```python
import json, os
work = "$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work"
os.makedirs(work, exist_ok=True)
ids = []
with open("$WSP_ROOT/wsp/practice_v2/practice.jsonl") as f:
    for line in f:
        r=json.loads(line)
        if r["split"]=="practice":
            ids.append(r["id"])
            if len(ids)>=128: break
with open(os.path.join(work,"sample_ids.json"),"w") as f: json.dump(ids,f)
print("saved", len(ids))
```