```python
# Recover state: list work files and inspect the latest prepared items/edit state
import os, json, glob
fs = sorted(glob.glob('*'), key=os.path.getmtime)
print([(f, os.path.getsize(f)) for f in fs[-15:]])
print(open('notes.md').read()[-1500:])
print(edited())
```