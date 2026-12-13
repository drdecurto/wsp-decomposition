```python
import json
# what was the source of the mean_deltas? Look at consensus files: v4 vs consensus
import numpy as np
for f in ['v4_meannorms.npy','consensus_meannorms.npy','consensus_sumnorms.npy','v4_sumnorms.npy']:
    try:
        a = np.load(f, allow_pickle=True)
        print(f, a.shape if hasattr(a,'shape') else type(a))
    except Exception as e: print(f, 'ERR', e)
```