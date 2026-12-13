```python
# Inspect work folder contents and current edit info
import os, json
work = "$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work"
print("work:", work)
for f in sorted(os.listdir(work))[:20]:
    p = os.path.join(work, f)
    sz = os.path.getsize(p)
    print(f, "size:", sz, "isfile:", os.path.isfile(p))
# edited folder
edited_dir = os.path.join(work, "edited")
if os.path.exists(edited_dir):
    items = os.listdir(edited_dir)
    print("edited files count:", len(items), "names:", items[:5])
# edit_info
for info in ["edit_info.json", "edit_info30.json"]:
    p = os.path.join(work, info)
    if os.path.exists(p):
        with open(p) as f:
            data = json.load(f)
        print(info, "keys:", list(data.keys())[:8], "num edits:", len(data.get("edits", [])) if isinstance(data.get("edits"), list) else "-")
# read notes if exists
notes = os.path.join(work, "notes.md")
if os.path.exists(notes):
    with open(notes) as f:
        txt = f.read()
    print("notes.md length:", len(txt))
    print("notes last 800 chars:", txt[-800:] if len(txt)>800 else txt)
else:
    print("no notes.md")
```

