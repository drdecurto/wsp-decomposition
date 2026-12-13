```python
# Hypothesis: the kernel exposes the task work directory under a different relative root; locate it before deciding whether to retain or validate the existing edit.
import os
print("cwd",os.getcwd())
for p in [".","..","../..","../../..","$WSP_ROOT/wsp","$WSP_ROOT/wsp/runs/ocgpt6luna_q8b_p10/work"]:
    try: print(p, os.listdir(p)[:30])
    except Exception as e: print(p,type(e).__name__,str(e)[:150])
```