```python
# Inspect the kernel server to understand load_original
import os, inspect
p='$WSP_ROOT/wsp/h/kernel_server.py'
try:
    src=open(p).read()
    print(src[:6000])
except Exception as e:
    print('cannot read', e)
```