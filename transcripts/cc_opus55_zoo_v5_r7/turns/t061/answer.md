```python
# Recover state: inspect fwd_6 outputs and kernel variables from run 53
import os, json, numpy as np
W='runs/cc_opus55_zoo_v5_r7/work'
print(sorted(os.listdir(W))[-30:])
d=sorted([x for x in os.listdir(W) if x.startswith('fwd_')]); print(d)
m=json.load(open(f'{W}/{d[-1]}/meta.json')); print({k:(v if len(str(v))<300 else str(v)[:300]) for k,v in m.items()})
print(os.listdir(f'{W}/{d[-1]}'))
print([k for k in globals().keys() if not k.startswith('_')][-40:])
```