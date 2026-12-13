```python
# Hypothesis: reading gen_1.jsonl failures will show whether wrong answers are mostly arithmetic errors, status errors, fact-copy errors, or numeric-format mismatches.
import json, os, collections

work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
recs = [json.loads(line) for line in open(os.path.join(work, "gen_1.jsonl"))]
print("n recs:", len(recs), "keys:", list(recs[0].keys()))
# Show one correct and one wrong example compactly
for r in recs[:5]:
    print("\nid:", r.get("id"), "correct:", r.get("correct"))
    print("completion:", r.get("completion", "")[:200].replace("\n"," "))
```