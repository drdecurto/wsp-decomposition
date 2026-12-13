```python
import json, os
run_dir = "$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work"
for name in ["edit_info.json","edit_info30.json"]:
    with open(os.path.join(run_dir, name)) as f:
        data = json.load(f)
    print(name, data)
```