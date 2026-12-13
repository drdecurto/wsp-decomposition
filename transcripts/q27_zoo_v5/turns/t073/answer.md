

The `load()`/`edited()`/`save_edit()` API and file layout need clarifying. Let me robustly inspect the edited directory and read each edit back via `safe_open`.

```python
# Robustly list + read the saved edited tensors and compute deltas vs originals
import os, torch
from safetensors import safe_open
WORK = "$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
edir = os.path.join(WORK, "edited")
files = sorted(os.listdir(edir))
print("edited dir files:")
for f in files:
    full = os.path.join(edir, f)
    print("  ", f, "size", os.path.getsize(full))
print()
ed = edited()
tot=0
for name in ed:
    o = load_original(name)
    p = os.path.join(edir, name + ".safetensors")
    with safe_open(p, framework="pt", device="cpu") as sf:
        e = sf.get_tensor(sf.keys()[0]).float()
    d = e - o
    rel = float(d.norm()/(o.norm()+1e-12))
    tot += float(d.norm())
    print("  %-42s relL2=%.5f  maxabs=%.4f" % (name, rel, float(d.abs().max())))
print("total delta L2 = %.4f" % tot)
```