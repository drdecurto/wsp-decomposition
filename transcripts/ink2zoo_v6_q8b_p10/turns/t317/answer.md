```python
# Reconstruct deltas: edit = original + a*mean? estimate a per tensor using load() and safe_open original
import torch, json
from safetensors import safe_open
idx = json.load(open("$WSP_ROOT/models/Qwen3-8B/model.safetensors.index.json"))
wm = idx["weight_map"]
def open_tensor(name):
    f = wm[name]
    with safe_open(f"$WSP_ROOT/models/Qwen3-8B/{f}", framework="pt") as sf:
        return sf.get_tensor(name)
for name in edited():
    orig = open_tensor(name).float()
    cur = load(name).float()
    d = cur - orig
    key = name.replace("model.layers.","").replace(".weight","")
    m = md[key]
    a = (d*m).sum()/(m*m).sum()
    res = d - a*m
    print(key, "d=%.4f a=%.4f cos=%.4f res=%.4f" % (d.norm(), a, torch.nn.functional.cosine_similarity(d.flatten(), m.flatten(), dim=0), res.norm()))
    del orig, cur, d
```