

The `load()` lookup path doesn't match my saved files. I need to inspect the kernel API to understand the exact `save_edit`/`load` conventions and how the edited dir is structured.

```python
import inspect
src = open("$WSP_ROOT/wsp/h/kernel_server.py").read()
print("len", len(src))
import re
# print function defs and any path construction
for m in re.finditer(r"def (load|load_original|save_edit|drop_edit|edited)\b", src):
    start = m.start()
    print("\n===== def", m.group(1), "=====")
    print(src[start:start+900])
# also show any WORK / edited dir constants
for kw in ["edited","WORK","work","MODEL_DIR","model_dir","EDIT_DIR","edit_dir"]:
    for mm in re.finditer(r".*"+kw+r".*", src):
        line = mm.group(0).strip()
        if len(line)<160 and ("=" in line or "def " in line):
            print("K:", line)
```