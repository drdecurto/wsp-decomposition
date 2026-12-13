```python
import json
group_id = "186725273545a0b0faf865fd"
with open("$WSP_ROOT/wsp/practice_v2/practice.jsonl") as f:
    for line in f:
        r = json.loads(line)
        if r["group_id"] == group_id and r["split"] == "practice":
            print("GOLD:", r["gold_response"][:500])
            print("PROMPT USER:", r["prompt"][-1]["content"][:400])
            break
```