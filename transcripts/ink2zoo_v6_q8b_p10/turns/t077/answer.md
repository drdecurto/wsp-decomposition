```python
import json
work = "$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
recs = [json.loads(l) for l in open(work+"/gen_1.jsonl")]
# show a few wrong_answer examples
wa = [r for r in recs if r["failure"]=="wrong_answer"][:3]
for r in wa:
    print("="*80)
    print(r["id"], r["family"], r["view"], r["language"])
    print(r["response"][:600])
```