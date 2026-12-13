```python
import numpy as np, json
tn = json.load(open('tensor_names.json'))
v4m = np.load('v4_meannorms.npy'); com = np.load('consensus_meannorms.npy')
v4s = np.load('v4_sumnorms.npy'); cos_ = np.load('consensus_sumnorms.npy')
order = np.argsort(-v4m)
print('TOP12 by v4_meannorms:')
for i in order[:12]:
    print(tn[i], 'v4m', round(v4m[i],4), 'cons_m', round(com[i],4), 'cons_s', round(cos_[i],3))
```