```python
import json, torch, numpy as np, os
work = "$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
md = torch.load(work+"/mean_deltas_top8.pt")
for k in md:
    full = f"model.layers.{k}.weight"
    orig = load_original(full)
    d = md[k].to(torch.float32)
    ratio = d.norm() / orig.norm()
    print(k, "orig_norm", float(orig.norm()), "delta_norm", float(d.norm()), "ratio", float(ratio))
```