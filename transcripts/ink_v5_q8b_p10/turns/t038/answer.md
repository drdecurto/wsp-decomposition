```python
# Find runs/work relative to practice
import os
base = "$WSP_ROOT/wsp/practice_v2"
for d in ["../runs/ink_v5_q8b_p10/work", "../../runs/ink_v5_q8b_p10/work", "../work", "../../work"]:
    p = os.path.join(base, d)
    p = os.path.abspath(p)
    if os.path.exists(p):
        print("FOUND:", p)
        try:
            items = sorted(os.listdir(p))[:10]
            print("  items:", items)
        except Exception as e:
            print("  list error:", e)
```

