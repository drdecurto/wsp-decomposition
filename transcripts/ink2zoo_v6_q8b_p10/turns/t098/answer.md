```python
import os
for p in ["$WSP_ROOT/wsp",
          "$WSP_ROOT/wsp/runs",
          "$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10",
          "$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"]:
    try:
        print(p, os.path.exists(p), os.listdir(p)[:20] if os.path.isdir(p) else None)
    except Exception as e:
        print(p, "ERR", e)
```