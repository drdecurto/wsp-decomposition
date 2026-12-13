```python
import json, os, torch
print(CONFIG.keys() if isinstance(CONFIG, dict) else CONFIG)
print(len(NAMES))
for i,n in enumerate(NAMES):
    if i<30: print(n)
print('...')
for n in NAMES:
    if 'norm' in n and 'model.norm' in n: print(n)
```