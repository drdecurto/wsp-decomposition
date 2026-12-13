```python
import json, os
run_dir = "$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work"
for name in ["edit_info.json","edit_info30.json","final_64.json"]:
    path = os.path.join(run_dir, name)
    if os.path.exists(path):
        with open(path) as f:
            data = json.load(f)
        print(name, "keys:", list(data.keys())[:10] if isinstance(data, dict) else type(data))
        if isinstance(data, dict) and "edit" in data:
            print("  edit name:", data["edit"])
        if isinstance(data, dict) and "strength" in data:
            print("  strength:", data["strength"])
        if isinstance(data, dict) and "results" in data:
            print("  results keys:", list(data["results"].keys())[:5])
```