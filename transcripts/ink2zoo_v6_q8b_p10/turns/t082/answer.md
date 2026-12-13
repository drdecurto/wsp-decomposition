```python
import json
work = "$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
recs = [json.loads(l) for l in open(work+"/gen_1.jsonl")]
wf = [r for r in recs if r["failure"]=="wrong_facts"][:6]
for r in wf:
    print("="*80)
    print(r["id"], r["view"], r["language"])
    print(r["response"][:400])
```