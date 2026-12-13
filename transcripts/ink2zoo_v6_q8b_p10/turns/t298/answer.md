```python
# hypothesis: check available memory and try loading one original tensor to measure edit size
import os
import psutil
print("available GB", psutil.virtual_memory().available / 1e9)
```