```python
import json, collections
work = "$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
recs = [json.loads(l) for l in open(work+"/gen_1.jsonl")]
# failure by view
print(collections.Counter((r["view"], r["failure"]) for r in recs if r["failure"]).most_common(15))
print()
print(collections.Counter(r["view"] for r in recs if r["failure"]).most_common())
print()
print(collections.Counter(r["language"] for r in recs if r["failure"]).most_common())
```