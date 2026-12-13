```python
import torch
# Look at the saved stats from prior analysis: tensor_stats.npy, v4_meannorms.npy, consensus files
for f in ['tensor_stats.npy','v4_meannorms.npy','v4_sumnorms.npy','consensus_meannorms.npy','consensus_sumnorms.npy']:
    try:
        a = np.load(f, allow_pickle=True)
        print(f, a.shape if hasattr(a,'shape') else type(a), a.dtype)
    except Exception as e:
        print(f, 'ERR', e)
```