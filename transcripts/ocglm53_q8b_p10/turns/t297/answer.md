```python
# check what happened to fwd_5/fwd_6 dirs
import os, json
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
print(sorted(os.listdir(W)))
for d in ['fwd_5','fwd_6','fwd_2']:
    p=os.path.join(W,d)
    print(d, os.path.isdir(p), sorted(os.listdir(p)) if os.path.isdir(p) else '')
```