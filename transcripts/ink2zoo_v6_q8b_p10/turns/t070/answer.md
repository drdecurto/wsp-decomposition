```python
import json
work = "$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
print(open(work+"/tensor_names.json").read()[:2000])
print(open(work+"/sample_ids.json").read()[:500])
```