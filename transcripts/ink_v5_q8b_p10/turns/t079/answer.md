```python
import json, os
# pick 8 ids: 4 wrong, 4 correct from gen_3
with open("gen_3_edited.jsonl") as f:
    rows = [json.loads(line) for line in f]
wrong_ids = [r["id"] for r in rows if r.get("failure")=="wrong_answer"]
correct_ids = [r["id"] for r in rows if r.get("failure") is None]
chosen = wrong_ids[:4] + correct_ids[:4]
# load gold responses from practice file into dict
gold = {}
with open("$WSP_ROOT/wsp/practice_v2/practice.jsonl") as f:
    for line in f:
        r = json.loads(line)
        if r["id"] in chosen:
            gold[r["id"]] = r["gold_response"]
items = [{"id": id, "completion": gold[id]} for id in chosen]
with open("teacher_items_8.json","w") as f:
    json.dump(items, f)
print("items count", len(items), "ids", [i["id"] for i in items])
```