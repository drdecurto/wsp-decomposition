```python
# Review earlier session code files in .kq to recover what was already analyzed
import os, glob
W = '$WSP_ROOT/wsp/runs/ink2zoo_v5_q8b_p10/work'
files = sorted(glob.glob(W+'/.kq/*'), key=os.path.getmtime)
for f in files:
    print(os.path.basename(f), os.path.getsize(f))
```