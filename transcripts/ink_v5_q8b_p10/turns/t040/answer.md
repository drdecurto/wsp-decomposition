```python
# Inspect existing generation results for failure categories
import json, os
work = "$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work"
def summarize(path):
    counts = {}
    total = 0
    with open(path) as f:
        for line in f:
            total += 1
            obj = json.loads(line)
            grade = obj.get("grade", {})
            for k,v in grade.items():
                counts[k] = counts.get(k,0) + (1 if v else 0)
    return total, counts
for fname in ["gen_3_original.jsonl", "gen_3_edited.jsonl", "gen_5_original.jsonl"]:
    p = os.path.join(work, fname)
    if os.path.exists(p):
        total, c = summarize(p)
        print(fname, "total:", total, "counts:", c)
```

