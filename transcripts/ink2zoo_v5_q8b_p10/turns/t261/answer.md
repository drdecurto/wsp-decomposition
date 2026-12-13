```python
# Check available memory and size of adapters
import os, torch
print(os.sysconf('SC_PAGE_SIZE')*os.sysconf('SC_PHYS_PAGES')/1e9, "GB total")
try:
    print(os.popen("free -g").read())
except Exception as e:
    print(e)
```