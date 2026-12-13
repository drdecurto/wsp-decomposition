`.kq` looks like the kernel's own queue: `code_N.py` matches the cells sent so far, and `out_N.json` holds their results. `code_1.py` is the original cell that failed, so reading it shows what it was meant to do and lets me fix line 5:

```python
import os
for f in [".kq/code_1.py", ".kq/out_1.json", ".kq/ready"]:
    print(f"===== {f}")
    with open(f) as fh:
        print(fh.read())
```