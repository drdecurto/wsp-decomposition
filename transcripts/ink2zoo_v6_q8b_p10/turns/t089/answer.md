```python
import json, torch, numpy as np
work = "$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
md = torch.load(work+"/mean_deltas_top8.pt")
# verify: compare with mean of all 13 adapter deltas
zoo = "$WSP_ROOT/wsp/zoo8b"
ADAPTERS = list(json.load(open(zoo+"/zoo.json")).keys())
k = "35.mlp.gate_proj"
full = f"model.layers.{k}.weight"
ds = []
for a in ADAPTERS:
    d = adapter_delta(a, full)
    ds.append(d)
mean_all = torch.stack([d.float() for d in ds]).mean(0)
print("cos with saved mean:", float(torch.nn.functional.cosine_similarity(mean_all.flatten(), md[k].flatten(), dim=0)))
print("norm ratio:", float(md[k].norm()/mean_all.norm()))
```