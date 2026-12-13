```python
# Check current state: work folder, notes, and environment
import os, json
w = "$WSP_ROOT/wsp/runs/ink2zoo_v5_q8b_p10/work"
print(os.path.exists(w))
print(os.listdir(w) if os.path.exists(w) else "missing")
```