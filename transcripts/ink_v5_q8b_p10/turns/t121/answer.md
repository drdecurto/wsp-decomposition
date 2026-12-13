```python
import os, glob, torch, json
work = "$WSP_ROOT/wsp/practice_v2"  # not needed
run_dir = "runs/ink_v5_q8b_p10/work"
print("files:", os.listdir(run_dir)[:20])
# check edited folder
edited_path = os.path.join(run_dir, "edited")
if os.path.isdir(edited_path):
    print("edited folder exists:", os.listdir(edited_path)[:10])
else:
    print("no edited folder")
# load notes
with open(os.path.join(run_dir, "notes.md")) as f:
    content = f.read()
print("notes length:", len(content))
print(content[-2000:])
```