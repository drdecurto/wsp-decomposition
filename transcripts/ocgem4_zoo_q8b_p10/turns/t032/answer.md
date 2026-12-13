```python
# Check current working directory and globals
import os
print("CWD:", os.getcwd())
print("Files in CWD:", os.listdir("."))
print("Defined globals:", [k for k in globals().keys() if not k.startswith("_")])
```