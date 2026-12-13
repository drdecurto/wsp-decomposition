```python
# Inspect state of work folder and practice data
import os, json
W = '$WSP_ROOT/wsp/practice_v4c'
print(os.listdir(W))
print(os.listdir('$WSP_ROOT/wsp'))
for root, dirs, files in os.walk(W):
    for f in files[:5]:
        print(os.path.join(root, f))
    break
```