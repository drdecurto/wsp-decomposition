```python
import os
cands = ["runs/ink2_v5_q8b_p10/work", "$WSP_ROOT/wsp/h/runs/ink2_v5_q8b_p10/work"]
for c in cands:
    print(repr(c), os.path.isdir(c))
print(os.getcwd())
print(os.listdir("."))
```