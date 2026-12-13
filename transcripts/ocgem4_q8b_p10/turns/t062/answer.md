```python
# Hypothesis: Check current working directory and globals in kernel.
import os
print("CWD:", os.getcwd())
print("Files in CWD:", os.listdir("."))
print("Globals:", [k for k in globals().keys() if not k.startswith("_")])
```