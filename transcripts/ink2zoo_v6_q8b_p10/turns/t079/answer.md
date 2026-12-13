```python
import json
ids = set()
work = "$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
for l in open(work+"/gen_1.jsonl"):
    ids.add(json.loads(l)["id"])
practice = {}
with open("$WSP_ROOT/wsp/practice_v2/practice.jsonl") as f:
    for line in f:
        r = json.loads(line)
        if r["id"] in ids:
            practice[r["id"]] = r
print(len(practice))
r = practice["7dd3cb0d2cd32a5f7beadf54"]
print(json.dumps(r["world"], ensure_ascii=False)[:500])
print(json.dumps(json.loads(r["gold_response"]), ensure_ascii=False)[:500])
```