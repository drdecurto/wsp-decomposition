```python
# Re-orient: list work folder, notes, kernel variables, zoo info
import os, json
print(sorted(os.listdir('.'))[:60])
print(open('notes.md').read()[-3000:])
print([k for k in globals().keys() if not k.startswith('_')][:80])
for a in ADAPTERS: print(a, ZOO_INFO[a]['description'][:150])
```