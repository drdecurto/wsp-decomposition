```python
# Inspect one generation record structure
import os, json
work = "$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work"
with open(os.path.join(work, "gen_5_original.jsonl")) as f:
    first = json.loads(f.readline())
    print("keys:", list(first.keys()))
    for k,v in first.items():
        if isinstance(v, dict):
            print(k, "dict keys:", list(v.keys())[:10], "values sample:", {sk: v[sk] for sk in list(v.keys())[:2]})
        elif isinstance(v, list):
            print(k, "list len:", len(v), "first few:", v[:2] if v else None)
        else:
            print(k, "value:", str(v)[:200])
```

