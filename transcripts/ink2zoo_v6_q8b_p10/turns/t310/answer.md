```python
# Compare saved edit vs mean_deltas_top8 and original
import torch
from safetensors.torch import load_file
import os
for f in sorted(os.listdir("edited")):
    name = f.replace(".safetensors","")
    t = load_file(os.path.join("edited", f))
    # load_file returns dict
    tt = list(t.values())[0]
    orig = load_original(name)
    d = tt.float() - orig.float()
    key = name.replace("model.layers.","").replace(".weight","")
    if key in md:
        m = md[key]
        print(name, "edit_norm=%.4f mean_norm=%.4f cos=%.4f maxabs=%.4f" % (d.norm(), m.norm(), torch.nn.functional.cosine_similarity(d.flatten(), m.flatten(), dim=0), d.abs().max()))
    else:
        print(name, "edit_norm=%.4f" % d.norm())
```