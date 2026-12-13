```python
import json, collections
work = "$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
grades = collections.Counter()
fail = collections.Counter()
keys_example = None
with open(work + "/gen_1.jsonl") as f:
    for line in f:
        d = json.loads(line)
        if keys_example is None:
            keys_example = list(d.keys()); print("keys:", keys_example)
        g = d.get("graders") or d.get("grade") or {}
        grades[str(d.get("correct", d.get("ok")))] += 1
print(grades)
```