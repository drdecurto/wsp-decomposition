```python
# Compare: which adapters flip wrong->right at the same strength; check ratio of gate/up vs down in top consensus, maybe find an "exact rational" signature.
import json, collections
work = "$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
base = {json.loads(l)["id"]: json.loads(l) for l in open(work + "/gen_2_original.jsonl")}
for s in ["s0.5", "s1", "s2", "s4"]:
    rows = [json.loads(l) for l in open(work + f"/gen_2_{s}.jsonl")]
    wr = [r["id"] for r in rows if r["correct"] and not base[r["id"]]["correct"]]
    rw = [r["id"] for r in rows if not r["correct"] and base[r["id"]]["correct"]]
    print(s, "wrong->right", len(wr), "right->wrong", len(rw))
```