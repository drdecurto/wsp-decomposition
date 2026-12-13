```python
# Compare edit vs mean delta, using load() which reads my edit
import torch, os
for name in edited():
    t = load(name).float()
    orig = load_original(name).float()
    d = t - orig
    key = name.replace("model.layers.","").replace(".weight","")
    m = md.get(key)
    if m is not None:
        cos = torch.nn.functional.cosine_similarity(d.flatten(), m.flatten(), dim=0).item()
        print(name, "edit=%.4f mean=%.4f cos=%.4f scale=%.3f" % (d.norm(), m.norm(), cos, (d*m).sum()/(m*m).sum()))
    else:
        print(name, "edit=%.4f nomean" % d.norm())
    del t, orig, d
```