```python
# Inspect adapter tensors and their norms; compare adapters
import torch, numpy as np
for a in ADAPTERS[:3]:
    ts = adapter_tensors(a)
    print(a, len(ts), ts[:3])
```