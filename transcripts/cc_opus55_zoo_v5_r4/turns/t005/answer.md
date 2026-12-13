The work folder holds only `.kq` and `edited`. There's no notes file, which explains the "no notes" output. Here's what those two directories contain:

```python
import os
WORK = os.getcwd()
for sub in [".kq", "edited"]:
    root = os.path.join(WORK, sub)
    print(f"== {sub}")
    n = 0
    for dp, dns, fns in os.walk(root):
        for f in sorted(fns):
            p = os.path.join(dp, f)
            print(f"{os.path.getsize(p):>10}  {os.path.relpath(p, WORK)}")
            n += 1
            if n >= 40: break
        if n >= 40: print("  ...truncated"); break
    if n == 0: print("  (empty)")
```