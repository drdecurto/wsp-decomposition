```python
# Check what was sent in teacher_forced pass and ID alignment
import json, os
wd = '$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work'
items = json.load(open(wd + '/tf_items.json'))
print(type(items), len(items))
print(json.dumps(items[:3], indent=1)[:800])
meta = json.load(open(wd + '/fwd_2/meta.json'))
print(meta.get('ids', 'no ids')[:10] if 'ids' in meta else list(meta))
```