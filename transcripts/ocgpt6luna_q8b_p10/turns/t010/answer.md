```python
# Hypothesis: paired gold/generated continuations produce a measurable late-MLP activation contrast that may localize the exact-rational formatting failure.
import json, os, numpy as np

folder = os.path.join(WORK, "fwd_2")
print("meta:", open(os.path.join(folder, "meta.json")).read()[:1200])
items = json.load(open(os.path.join(WORK, "fraction_contrast_items.json")))
print("items:", len(items), "ordering:", [x["completion"] for x in items[:4]])
for layer in (32, 33, 34, 35):
    path = os.path.join(folder, f"mlp_act_L{layer}.npy")
    a = np.load(path, mmap_mode="r")
    print("layer", layer, "shape", a.shape, "dtype", a.dtype)
```