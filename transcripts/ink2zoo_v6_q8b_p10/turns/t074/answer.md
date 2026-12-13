```python
import numpy as np, json
work = "$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
tn = json.load(open(work+"/tensor_names.json"))
ts = np.load(work+"/tensor_stats.npy")
# guess columns: print sorted by col0
for i in np.argsort(-ts[:,0])[:12]:
    print(tn[i], ts[i])
print()
for i in np.argsort(-ts[:,2])[:8]:
    print(tn[i], ts[i])
```