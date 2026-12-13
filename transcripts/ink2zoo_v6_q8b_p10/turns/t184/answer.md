```python
import os, json
W='$WSP_ROOT/runs/ink2zoo_v6_q8b_p10/work'
print(os.path.isdir(W))
for f in sorted(os.listdir(W)):
    print(f, os.path.getsize(os.path.join(W,f)) if os.path.isfile(os.path.join(W,f)) else 'dir')
```