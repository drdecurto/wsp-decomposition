```python
import os, sys, inspect
# Find save_edit / drop_edit functions in sys.modules
mod = None
for name, m in sys.modules.items():
    if hasattr(m, "save_edit") and callable(getattr(m,"save_edit",None)):
        mod = m
        break
print("found module", mod.__name__ if mod else "none")
if mod:
    save = getattr(mod, "save_edit")
    drop = getattr(mod, "drop_edit")
    print("save_edit callable:", callable(save))
    print("drop_edit callable:", callable(drop))
# Inspect 'edited' item in cwd
edited_path = "./edited"
print("edited exists:", os.path.exists(edited_path))
if os.path.exists(edited_path):
    if os.path.isfile(edited_path):
        with open(edited_path) as f:
            print("edited file size chars:", len(f.read())[:200])
    else:
        print("edited dir contents:", os.listdir(edited_path)[:20])
```