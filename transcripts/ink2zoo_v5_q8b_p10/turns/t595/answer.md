```python
import struct, json
p='$WSP_ROOT/wsp/zoo8b/v2_mined.safetensors'
with open(p,'rb') as f:
    n = struct.unpack('<Q', f.read(8))[0]
    meta = json.loads(f.read(n))
items=[(k,v) for k,v in meta.items() if k!='__metadata__']
for k,v in items[:6]:
    print(k, v['dtype'], v['shape'], v['data_offsets'])
```