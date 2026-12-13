```python
import numpy as np, json
summary = json.load(open("runs/ocqwen38max_zoo_q8b_p10/work/adapter_norms.json"))

# layer profile averaged across adapters (squared norms averaged, sqrt'd)
layers = list(range(36))
agg = {}
for l in layers:
    v = np.mean([summary[a]["layers"].get(str(l), summary[a]["layers"].get(l, 0))**2 for a in summary])
    agg[l] = np.sqrt(v)
top_layers = sorted(agg.items(), key=lambda x:-x[1])[:12]
print("top layers by adapter delta norm:", [(l, round(v,2)) for l,v in top_layers])

import matplotlib
```