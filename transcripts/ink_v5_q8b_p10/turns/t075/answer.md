```python
import os, glob, json
for p in glob.glob("req_*.json"):
    with open(p) as f: print(p, f.read()[:200])
```