```python
# List directories near the model/work area
import os
base = "$WSP_ROOT"
for entry in sorted(os.listdir(base))[:30]:
    p = os.path.join(base, entry)
    if os.path.isdir(p):
        # list first 5 items
        items = sorted(os.listdir(p))[:8]
        print(entry, "->", items)
```

