```python
import os, json

work = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"
for name in ["gen_1.jsonl", "sample_ids.json", "set_a.json"]:
    p = os.path.join(work, name)
    print(f"=== {name} ===")
    if name.endswith(".jsonl"):
        with open(p) as f:
            for i, line in enumerate(f):
                if i >= 3: break
                print(line[:500])
                print("---")
    else:
        with open(p) as f:
            data = json.load(f)
        print(json.dumps(data, indent=1)[:3000])
```