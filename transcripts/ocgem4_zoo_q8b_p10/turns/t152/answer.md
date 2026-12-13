```python
# Hypothesis: Find current working directory and inspect variables in the kernel.
import os
print("CWD:", os.getcwd())
print("Files in CWD:", os.listdir("."))
user_vars = [k for k in globals().keys() if not k.startswith("_")]
print("Kernel vars:", user_vars)
```