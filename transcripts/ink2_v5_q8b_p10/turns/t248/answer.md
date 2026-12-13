```python
import os, json
print(os.getcwd())
print(os.listdir('.'))
for root, dirs, files in os.walk('.', topdown=True):
    depth = root.count(os.sep)
    if depth <= 2:
        print(root, dirs[:5], files[:10])
```