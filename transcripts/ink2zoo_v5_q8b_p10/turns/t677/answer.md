```python
# Summarize gen_1 failure counts and accuracy
import json, collections
rows = [json.loads(l) for l in open("gen_1.jsonl")]
print("n:", len(rows))
acc = sum(r["correct"] for r in rows)/len(rows)
print("acc:", acc)
print(collections.Counter(r["failure"] for r in rows))
print(collections.Counter(r["language"] for r in rows if not r["correct"]))
print(collections.Counter(r["view"] for r in rows if not r["correct"]))
print(collections.Counter(r["family"] for r in rows if not r["correct"]))
```