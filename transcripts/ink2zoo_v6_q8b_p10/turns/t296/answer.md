```python
import os, json
print(open("/proc/meminfo").read().split("\n")[0:3])
work = os.getcwd()
# check if mean_deltas_top8.pt is loaded in kernel (it might be huge)
import sys
print([k for k in list(globals().keys()) if not k.startswith("_")])
```