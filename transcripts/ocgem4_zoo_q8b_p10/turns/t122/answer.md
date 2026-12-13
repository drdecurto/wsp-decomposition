```python
# Hypothesis: Find current working directory and list variables in scope.
import os
print("CWD:", os.getcwd())
print("User vars:", [k for k in globals().keys() if not k.startswith("_")])
```