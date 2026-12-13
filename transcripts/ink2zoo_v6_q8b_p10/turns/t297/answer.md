```python
# hypothesis: inspect kernel memory usage and free large variables; then measure current edit delta sizes
import gc, os, numpy as np
# drop the huge mean_deltas_top8 tensor if present (1.6GB file already saved)
for k in list(globals().keys()):
    if k in ("mean_deltas_top8", "mean_deltas"):
        try:
            v = globals()[k]
            print(k, type(v), "deleting")
            del globals()[k]
        except Exception as e:
            print(k, "err", e)
gc.collect()
try:
    import torch
    print("mem allocated GB", torch.cuda.is_available())
except Exception as e:
    print(e)
```