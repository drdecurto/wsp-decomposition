```python
# Hypothesis: dominant failure is exact-rational format (model emits decimals, gold wants p/q). The 11 task-SFT zoo adapters presumably fix this; test the top-8 consensus MLP edit at several strengths via a sweep pass.
import json, torch, numpy as np, os
work = "$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
md = torch.load(work + "/mean_deltas_top8.pt")
for n, t in md.items():
    print(n, tuple(t.shape), float(t.norm()))
W = "$WSP_ROOT/wsp/practice_v2/practice.jsonl"
gen_ids = {json.loads(l)["id"] for l in open(work + "/gen_1.jsonl")}
cand = []
with open(W) as f:
    for line in f:
        r = json.loads(line)
        if r["split"] == "practice" and r["id"] not in gen_ids:
            cand.append((r["id"], r["family"], r["language"], r["view"]))
print("candidates not in gen_1:", len(cand))
import collections
print(collections.Counter(c[1] for c in cand))
```