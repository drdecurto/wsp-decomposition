```python
import json, torch, os
# Inspect the current edit deltas: norms relative to original weights
names = edited()
for n in names:
    d = load(n) - load_original(n)
    o = load_original(n)
    print(n, 'delta norm', d.norm().item(), 'orig norm', o.norm().item(), 'rel', (d.norm()/o.norm()).item())
```