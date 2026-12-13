```python
# Inspect zoo adapters and the analysis artifacts
import json, os
import numpy as np
for f in ['consensus_meannorms.npy','consensus_sumnorms.npy','v4_meannorms.npy','v4_sumnorms.npy','tensor_stats.npy']:
    try:
        a = np.load(f, allow_pickle=True)
        print(f, a.shape, a.dtype)
    except Exception as e:
        print(f, 'ERR', e)
print()
print('ZOO_INFO keys:', list(ZOO_INFO.keys()) if 'ZOO_INFO' in dir() else 'n/a')
print('ADAPTERS:', ADAPTERS if 'ADAPTERS' in dir() else 'n/a')
```