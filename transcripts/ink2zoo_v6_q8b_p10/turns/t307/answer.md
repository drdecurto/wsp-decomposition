```python
# Inspect gen logs and edited folder
import os, json
print("edited dir:", sorted(os.listdir("edited")) if os.path.isdir("edited") else "not dir")
for f in ["gen_1.jsonl"]:
    print("===", f, os.path.getsize(f))
    # print first line keys and first 2 lines truncated
    with open(f) as fh:
        for i, line in enumerate(fh):
            if i >= 2: break
            d = json.loads(line)
            print({k: (str(v)[:300]) for k, v in d.items()})
```