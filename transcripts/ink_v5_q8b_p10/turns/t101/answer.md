```python
import os, json
# inspect edit info files
for f in ["edit_info.json","edit_info30.json"]:
    if os.path.exists(f):
        with open(f) as fh:
            print(f, json.load(fh))
# list all files with "edit" or "gate"
allf = [f for f in os.listdir(".") if "edit" in f or "gate" in f or f.endswith(".pt") or f.endswith(".bin")]
print("relevant files:", allf[:30])
```