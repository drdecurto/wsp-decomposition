```python
# Understand current edit vs original and vs zoo deltas
import torch, json, os
import numpy as np
names = json.load(open('tensor_names.json'))
print(type(names), len(names) if hasattr(names,'__len__') else '')
print(names[:5] if isinstance(names, list) else list(names)[:5])
```