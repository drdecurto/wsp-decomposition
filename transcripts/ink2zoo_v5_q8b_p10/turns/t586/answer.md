```python
import resource
print('AS', resource.getrlimit(resource.RLIMIT_AS))
print('RSS', resource.getrlimit(resource.RLIMIT_RSS))
print('DATA', resource.getrlimit(resource.RLIMIT_DATA))
import os
print('size', os.path.getsize('$WSP_ROOT/wsp/zoo8b/v2_mined.safetensors'))
```