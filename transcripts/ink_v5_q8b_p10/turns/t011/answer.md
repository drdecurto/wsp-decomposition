```python
import json, os
work = "$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work"
with open(os.path.join(work,"sample_ids.json")) as f: ids = json.load(f)[:8]
items = []
with open("$WSP_ROOT/wsp/practice_v2/practice.jsonl") as f:
    for line in f:
        r=json.loads(line)
        if r["id"] in ids and r["split"]=="practice":
            items.append({"id":r["id"],"completion":"gold"})
            if len(items)>=8: break
with open(os.path.join(work,"gold_items.json"),"w") as f: json.dump(items,f)
print("items", len(items))
```