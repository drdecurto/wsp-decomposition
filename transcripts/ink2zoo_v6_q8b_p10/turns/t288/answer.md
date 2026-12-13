```python
import json, os, torch
work = os.getcwd()
for f in ["mean_deltas_top8.pt", "tensor_names.json", "tensor_stats.npy"]:
    p = os.path.join(work, f)
    print(f, os.path.getsize(p))
tn = json.load(open(os.path.join(work, "tensor_names.json")))
print(type(tn), str(tn)[:2000])
```