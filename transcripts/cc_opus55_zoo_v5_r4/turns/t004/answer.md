The kernel already starts inside the work folder (`.../runs/cc_opus55_zoo_v5_r4/work`). The original line 5 failed because it added `runs/cc_opus55_zoo_v5_r4/work` on top of that path, so it looked for the folder inside itself. The fix is to use `"."` or `os.getcwd()` as the work path. Here's what's in it:

```python
import os
WORK = os.getcwd()
print("WORK:", WORK)
for name in sorted(os.listdir(WORK)):
    p = os.path.join(WORK, name)
    kind = "dir " if os.path.isdir(p) else f"{os.path.getsize(p):>10}"
    print(kind, name)
```