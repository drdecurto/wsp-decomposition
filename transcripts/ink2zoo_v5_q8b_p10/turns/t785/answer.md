```python
# List work folder contents and check practice data stats
import os, json
W = '$WSP_ROOT/runs/ink2zoo_v5_q8b_p10/work'
for f in sorted(os.listdir(W)):
    print(f, os.path.getsize(os.path.join(W,f)) if os.path.isfile(os.path.join(W,f)) else '<dir>')
```