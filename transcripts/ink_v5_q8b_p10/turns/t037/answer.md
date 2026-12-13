```python
# Access allowed paths only
import os
allowed_paths = [
    "$WSP_ROOT/models/Qwen3-8B",
    "$WSP_ROOT/wsp/practice_v2",
]
for p in allowed_paths:
    print(p, "exists:", os.path.exists(p))
if os.path.exists("$WSP_ROOT/wsp/practice_v2"):
    items = sorted(os.listdir("$WSP_ROOT/wsp/practice_v2"))[:15]
    print("practice items:", items)
# try relative to practice path for runs
for d in ["runs", "work", "../runs", "../../runs"]:
    p = os.path.join("$WSP_ROOT/wsp/practice_v2", d)
    if os.path.exists(p):
        print("relative runs/work:", p, "exists")
```

