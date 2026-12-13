```python
import os, json
W="$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
print(os.path.exists(W))
for f in sorted(os.listdir(W)):
    print(f)
```