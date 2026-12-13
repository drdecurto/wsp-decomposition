```python
import json, os
folder="$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work/fwd_4"
with open(os.path.join(folder,"meta.json")) as f: meta=json.load(f)
print(meta)
# Check for texts file
for k,v in meta.items():
    print(k, v if not isinstance(v,list) else len(v))
# List directory
print("files:", os.listdir(folder))
```