```python
p='$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work/'
import os, json
print(os.listdir(p+'fwd_2'))
print(open(p+'fwd_2/meta.json').read()[:2000] if os.path.exists(p+'fwd_2/meta.json') else 'no meta')
print(open(p+'tf_items.json').read()[:500])
```