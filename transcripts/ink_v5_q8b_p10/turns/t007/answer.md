```python
import json, collections
file = "$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work/gen_1.jsonl"
failures = collections.Counter()
examples = []
with open(file) as f:
    for line in f:
        obj = json.loads(line)
        if not obj.get("correct"):
            failures[obj.get("failure")] += 1
            if len(examples) < 5:
                examples.append(obj)
print("failure counts:", failures)
for ex in examples:
    print("id", ex["id"], "lang", ex["language"], "view", ex["view"], "family", ex["family"], "expected_status", ex["expected_status"], "failure", ex["failure"], "completion", ex.get("completion")[:200])
```