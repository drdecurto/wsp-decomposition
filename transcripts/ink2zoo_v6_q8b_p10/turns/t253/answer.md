```python
import os, json, torch
from safetensors.torch import load_file
W="$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
ed=os.path.join(W,"edited")
tot=0
for f in sorted(os.listdir(ed)):
    name=f[:-len(".safetensors")]
    a=load_file(os.path.join(ed,f))
    t=a[list(a.keys())[0]] if len(a)>1 else a[list(a.keys())[0]]
    print(name, list(a.keys())[:2], tuple(t.shape), t.dtype)
    break
print("config files done")
```