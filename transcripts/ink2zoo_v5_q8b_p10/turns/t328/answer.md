```python
import json, collections
rows = [json.loads(l) for l in open("gen_1.jsonl")]
print(len(rows))
print(collections.Counter(r["failure"] for r in rows))
print(collections.Counter(r["view"] for r in rows))
acc = sum(r["correct"] for r in rows)/len(rows)
print("acc", acc)
```