```python
# Hypothesis: gen_1 failure field encodes categories; inspect boundary failures directly and search responses for '?' and 'null'.
import json, collections
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
rows=[json.loads(l) for l in open(work+"/gen_1.jsonl")]
print("keys", rows[0].keys())
print("failure values", collections.Counter(r.get("failure") for r in rows).most_common(10))
bound=[r for r in rows if r.get("view")=="boundary"]
print("boundary n", len(bound), "correct", sum(r["correct"] for r in bound))
fail=collections.Counter(r.get("failure") for r in bound if not r["correct"])
print("boundary failures", fail)
# show a few wrong boundary responses
shown=0
for r in bound:
    if not r["correct"] and shown<3:
        shown+=1
        print("\n----", r["id"], r["family"], r["language"], "failure:", r["failure"], "expected:", r.get("expected_status"))
        print(r["response"][:500])
```