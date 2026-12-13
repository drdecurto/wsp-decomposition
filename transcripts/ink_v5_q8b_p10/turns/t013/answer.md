```python
import json
file = "$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work/gen_1.jsonl"
with open(file) as f:
    for i, line in enumerate(f):
        obj = json.loads(line)
        if obj["failure"] == "wrong_facts" and obj["language"] == "en":
            print("WRONG FACTS:", obj["id"], obj["view"], obj["family"], obj["expected_status"])
            print(obj["response"][:500])
            break
```