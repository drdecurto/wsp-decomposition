```python
import json
with open("gen_3_edited.jsonl") as f:
    edited = [json.loads(line) for line in f]
wrong_ids = [r["id"] for r in edited if r.get("failure")=="wrong_answer"]
print("wrong_answer count", len(wrong_ids))
print(wrong_ids[:8])
# get gold for first wrong from practice file for id
with open("$WSP_ROOT/wsp/practice_v2/practice.jsonl") as f:
    for line in f:
        r = json.loads(line)
        if r["id"] in wrong_ids[:3]:
            print("id", r["id"], "family", r["family"], "view", r["view"], "group", r["group_id"])
            print("gold snippet:", r["gold_response"][:200])
            break
```