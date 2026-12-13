```python
# Hypothesis: the probe file exists, but the forward tool requires a path within its configured work directory; resolve that directory before retrying.
import os
print("cwd",os.getcwd())
print("work candidates")
for p in ["$WSP_ROOT/wsp/runs/ocgpt6luna_zoo_q8b_p10/work",
          "runs/ocgpt6luna_zoo_q8b_p10/work",
          os.path.join(os.getcwd(),"runs/ocgpt6luna_zoo_q8b_p10/work")]:
    try: print(p,os.path.realpath(p),os.path.exists(p),os.listdir(p)[:4] if os.path.isdir(p) else "")
    except Exception as e: print(type(e).__name__,str(e)[:100])
```