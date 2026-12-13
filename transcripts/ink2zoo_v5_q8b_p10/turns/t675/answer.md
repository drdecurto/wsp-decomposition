```python
# Locate the work folder / current directory
import os
print("cwd:", os.getcwd())
print(os.listdir("."))
for cand in ["runs", "$WSP_ROOT/wsp/runs", "$WSP_ROOT/runs"]:
    print(cand, os.path.exists(cand))
```