```python
# Hypothesis: adapters share consensus low-rank directions; measure per-tensor delta norms and cross-adapter agreement
import numpy as np, torch, math, os, json
ad = list(ZOO_INFO.keys()) if 'ZOO_INFO' in dir() else None
print('ZOO_INFO in globals:', ad is not None)
if ad: print(ad)
```