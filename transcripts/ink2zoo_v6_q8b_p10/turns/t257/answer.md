```python
import os, json, torch
from safetensors.torch import load_file
W="$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
ed=os.path.join(W,"edited")
for f in sorted(os.listdir(ed)):
    name=f[:-len(".safetensors")]
    t=load_file(os.path.join(ed,f))['t']
    o=load_original(name)
    d=t-o
    print(name, "rel_norm=%.4f absmax=%.2e"%((d.norm()/o.norm()).item(), d.abs().max().item()))
```