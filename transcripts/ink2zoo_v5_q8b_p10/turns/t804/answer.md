```python
# Check system memory and what's consuming it
import os
def mem():
    with open('/proc/meminfo') as f:
        for l in f:
            if l.startswith(('MemAvailable','MemTotal','MemFree','SwapTotal','SwapFree')):
                print(l.strip())
mem()
import json
```