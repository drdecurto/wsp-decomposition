```python
# Inspect practice rows and work folder
import json, os
base = "$WSP_ROOT"
work = base + "/runs/ink2_v5_q8b_p10/work"
print(os.listdir(work) if os.path.exists(work) else "no work dir")
with open(base + "/wsp/practice_v2/practice.jsonl") as f:
    rows = [json.loads(l) for l in f]
print(len(rows), rows[0].keys())
r = rows[0]
print("id", r["id"], "split", r["split"], "family", r["family"], "lang", r["language"], "view", r["view"])
print("PROMPT:", json.dumps(r["prompt"])[:1500])
print("WORLD:", json.dumps(r["world"])[:500])
print("GOLD:", r["gold_response"][:800])
```