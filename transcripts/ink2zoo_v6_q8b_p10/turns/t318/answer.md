```python
# Load analysis arrays to reconstruct edit construction
import numpy as np
names = json.load(open("tensor_names.json"))
ts = np.load("tensor_stats.npy")
cmn = np.load("consensus_meannorms.npy")
csn = np.load("consensus_sumnorms.npy")
v4mn = np.load("v4_meannorms.npy")
v4sn = np.load("v4_sumnorms.npy")
print("tensor_names n=", len(names), "ts cols=", ts.shape)
order = np.argsort(-ts[:,0])
for i in order[:15]:
    print(names[i], "ts=", ts[i], "cmn=%.3f v4mn=%.3f" % (cmn[i], v4mn[i]))
```