```python
# Analyze pass-1 generation results: failure counts, accuracy by view/language/family
import json
from collections import Counter
rows = [json.loads(l) for l in open("gen_1.jsonl")]
print("n =", len(rows))
print("accuracy:", sum(r["correct"] for r in rows)/len(rows))
print("failures:", Counter(r["failure"] for r in rows))
print("finish:", Counter(r["finish_reason"] for r in rows))
print("by view:", {v: round(sum(r["correct"] for r in rows if r["view"]==v)/sum(1 for r in rows if r["view"]==v),3) for v in sorted(set(r["view"] for r in rows))})
print("by language:", {v: round(sum(r["correct"] for r in rows if r["language"]==v)/sum(1 for r in rows if r["language"]==v),3) for v in sorted(set(r["language"] for r in rows))})
print("by family:", {v: round(sum(r["correct"] for r in rows if r["family"]==v)/sum(1 for r in rows if r["family"]==v),3) for v in sorted(set(r["family"] for r in rows))})
print("expected_status:", Counter(r["expected_status"] for r in rows))
```