```python
import json
W="$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
rows=[json.loads(l) for l in open(os.path.join(W,"gen_2_s4.jsonl"))]
for d in rows[:400]:
    if d.get("correct"):
        print("CORRECT", d["id"][:8], d["view"], d["language"])
```