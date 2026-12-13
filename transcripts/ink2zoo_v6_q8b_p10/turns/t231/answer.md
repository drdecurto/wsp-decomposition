```python
# Inspect zoo adapter consensus norm rankings stored earlier
import numpy as np
mn = np.load('consensus_meannorms.npy')
sn = np.load('consensus_sumnorms.npy')
tn = json.load(open('tensor_names.json'))
order = np.argsort(-mn)
for i in order[:15]:
    print('%4d %-45s mean=%.3e sum=%.3e'%(i, tn[i], mn[i], sn[i]))
print()
print('total tensors', len(tn))
```