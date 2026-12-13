```python
# List the wsp-based work folder
import os
W = '$WSP_ROOT/wsp/runs/ink2zoo_v5_q8b_p10/work'
for f in sorted(os.listdir(W)):
    p = os.path.join(W,f)
    print(f, os.path.getsize(p) if os.path.isfile(p) else '<dir>')
```