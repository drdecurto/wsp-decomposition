```python
import os
# check free memory
try:
    with open("/proc/meminfo") as f:
        info=dict(l.split(":",1) for l in f.read().strip().splitlines())
    print({k:info[k].strip() for k in ["MemTotal","MemAvailable","MemFree"]})
except Exception as e:
    print(e)
print("ADAPTERS", ADAPTERS)
```