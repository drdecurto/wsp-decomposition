```python
import json, os
rows = []
with open("$WSP_ROOT/wsp/practice_v2/practice.jsonl") as f:
    for line in f:
        r=json.loads(line)
        if r["split"]=="practice":
            rows.append(r)
            if len(rows)>=100: break
print("loaded", len(rows))
# save ids to file
ids = [r["id"] for r in rows]
with open("$WSP_ROOT/wsp/practice_v2/sample_ids.json","w") as f: json.dump(ids,f)
print("ids saved")
```