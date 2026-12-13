```python
# Hypothesis: the kernel exposes the permitted write directory through its working directory or predefined variables; inspect paths before saving the baseline.
import os
print("cwd:", os.getcwd())
print("work-related globals:", {k: v for k, v in globals().items() if "work" in k.lower() and isinstance(v, (str, os.PathLike))})
print("cwd entries:", os.listdir(os.getcwd())[:30])
```