```python
# Check zoo file sizes and available memory
import os, glob
for f in sorted(glob.glob("$WSP_ROOT/wsp/zoo8b/*")):
    print(os.path.basename(f), os.path.getsize(f)//2**20, "MB")
print(open("/proc/meminfo").read().split("\n")[:3])
```