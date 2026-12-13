```python
# Inspect sweep results and sample wrong-answer failures by view
import os, json
from collections import Counter
work = "$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work"
def agg_path(path):
    correct = 0; total = 0; fails = Counter(); views = Counter()
    with open(path) as f:
        for line in f:
            obj = json.loads(line)
            total += 1
            if obj.get("correct"): correct += 1
            else: fails[obj.get("failure","?")] += 1
            views[obj.get("view","?")] += 1
    return correct, total, dict(fails), dict(views)
for label, fname in [("orig","gen_5_original.jsonl"), ("s0.5","gen_5_s0.5.jsonl"), ("s1","gen_5_s1.jsonl"), ("s2","gen_5_s2.jsonl")]:
    p = os.path.join(work, fname)
    if os.path.exists(p):
        c, t, f, v = agg_path(p)
        print(label, "correct:", c, "/", t, "fails:", f)
# Show failure by view for original on gen_5
c,t,f,v = agg_path(os.path.join(work,"gen_5_original.jsonl"))
print("view counts orig:", v)
# Show a wrong_answer sample response truncated
with open(os.path.join(work,"gen_5_original.jsonl")) as f:
    for line in f:
        obj = json.loads(line)
        if not obj.get("correct") and obj.get("failure") == "wrong_answer" and obj.get("view") == "counterfactual":
            print("counterfactual wrong_answer id", obj["id"], "resp first 300:", obj["response"][:300])
            break
```

