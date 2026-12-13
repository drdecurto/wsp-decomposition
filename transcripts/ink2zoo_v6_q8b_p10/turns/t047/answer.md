```python
# Memory pressure: clear lingering variables from earlier cells
import gc, sys
for v in list(globals().keys()):
    if v.startswith('deltas') or v.startswith('ds') or v.startswith('ref') or v.startswith('norms'):
        del globals()[v]
gc.collect()
import torch
print('allocated GB', torch.cuda.memory_allocated() if torch.cuda.is_available() else 'cpu')
import resource
print('max RSS MB', resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024)
```