```python
# Locate the work folder
import os
print(os.getcwd())
print(os.listdir(os.getcwd()))
for root, dirs, files in os.walk(os.getcwd()):
    if 'runs' in root.split(os.sep):
        print(root, dirs[:5], files[:10])
        break
```