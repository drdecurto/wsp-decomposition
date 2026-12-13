```python
import os, sys
print("cwd:", os.getcwd())
# find work path
for root, dirs, files in os.walk("$WSP_ROOT") :
    if "ink_v5_q8b_p10" in root:
        print("found:", root)
        break
```