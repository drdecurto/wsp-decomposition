```python
# Check the edited directory and other files
import os, json

WORK = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"

# List edited directory
edited_path = os.path.join(WORK, "edited")
if os.path.exists(edited_path):
    print("edited/ contents:")
    for f in os.listdir(edited_path):
        fp = os.path.join(edited_path, f)
        print(f"  {f}: {os.path.getsize(fp)} bytes")
else:
    print("No edited directory")

# Check sample_ids.json
sample_ids_path = os.path.join(WORK, "sample_ids.json")
if os.path.exists(sample_ids_path):
    with open(sample_ids_path) as f:
        sample_ids = json.load(f)
    print(f"\nsample_ids.json type: {type(sample_ids).__name__}")
    if isinstance(sample_ids, dict):
        for k, v in sample_ids.items():
            if isinstance(v, list):
                print(f"  {k}: {len(v)} items, first 3: {v[:3]}")
            else:
                print(f"  {k}: {v}")

# Check set_a.json
set_a_path = os.path.join(WORK, "set_a.json")
if os.path.exists(set_a_path):
    with open(set_a_path) as f:
        set_a = json.load(f)
    print(f"\nset_a.json type: {type(set_a).__name__}")
    if isinstance(set_a, list):
        print(f"  {len(set_a)} items")
        if set_a:
            print(f"  First item: {set_a[0] if not isinstance(set_a[0], dict) else list(set_a[0].keys())}")
```