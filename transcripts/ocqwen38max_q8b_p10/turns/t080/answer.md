```python
# Hypothesis: inspect concrete wrong_answer generations to see whether failures are format (decimal) vs math vs JSON token choices.
import json, collections
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
rows=[json.loads(l) for l in open(work+"/gen_1.jsonl")]
wrong=[r for r in rows if r.get("failure")=="wrong_answer"]
print(len(wrong))
for r in wrong[:5]:
    print("\n----", r["family"], r["language"], r["view"], "tokens", r["completion_tokens"])
    print(r["response"][:400])
```