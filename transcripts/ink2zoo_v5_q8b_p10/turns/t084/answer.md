```python
# Look at a few failing examples to understand error modes
import json
w = "$WSP_ROOT/wsp/runs/ink2zoo_v5_q8b_p10/work"
rows = [json.loads(l) for l in open(w+"/gen_1.jsonl")]
fails = [r for r in rows if not r["correct"]]
for r in fails[:3]:
    print("="*80)
    print(r["id"], r["language"], r["view"], r["family"], "expected:", r["expected_status"], "failure:", r["failure"])
    print((r.get("response") or "")[:600])
```