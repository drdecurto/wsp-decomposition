```python
import struct, json, io, numpy as np
p='$WSP_ROOT/wsp/zoo8b/v2_mined.safetensors'
with open(p,'rb') as f:
    n = struct.unpack('<Q', f.read(8))[0]
    header = f.read(n)
    meta = json.loads(header)
print(len(meta))
ks = list(meta.keys())
print(ks[:8])
print(meta[ks[0]])
```