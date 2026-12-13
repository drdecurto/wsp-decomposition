```python
import json
file = "$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work/gen_1.jsonl"
with open(file) as f:
    for line in f:
        obj = json.loads(line)
        if obj["failure"] == "wrong_answer" and obj["language"] == "en" and obj["view"] == "base":
            print("RESPONSE:", obj["response"][:400])
            print("EXPECTED STATUS:", obj["expected_status"], "GROUP:", obj["group_id"])
            break
```