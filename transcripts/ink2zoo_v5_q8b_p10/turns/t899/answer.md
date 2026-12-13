```python
import json, os, glob
work='$WSP_ROOT/wsp/runs/ink2zoo_v5_q8b_p10/work'
d=json.load(open(work+'/adapter_norm2.json'))
print(list(d.keys()))
for k,v in d.items():
    print(k, len(v), list(v.items())[:2])
```