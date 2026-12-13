```python
# Diagnose memory hogs: list global variables by size
import sys, gc
gc.collect()
big = []
for name, val in list(globals().items()):
    try:
        s = sys.getsizeof(val)
    except Exception:
        s = 0
    big.append((s, name))
big.sort(key=lambda x:-x[0])
for s, n in big[:30]:
    print(n, s)
```