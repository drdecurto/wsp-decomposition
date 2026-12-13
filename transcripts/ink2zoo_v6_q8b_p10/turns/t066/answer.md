```python
import json, os, collections
work = "$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
recs = [json.loads(l) for l in open(work+"/gen_1.jsonl")]
print(len(recs))
print("correct:", sum(r["correct"] for r in recs))
print(collections.Counter(r["failure"] for r in recs))
print(collections.Counter(r["family"] for r in recs))
print(collections.Counter(r["view"] for r in recs))
```