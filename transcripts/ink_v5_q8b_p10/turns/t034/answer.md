```python
# Search broadly for work folders and saved edits
import os, subprocess, sys
res = subprocess.run(["find","$SCRATCH","-maxdepth","4","-name","notes.md","2>/dev/null"], capture_output=True, text=True)
print("notes.md:", res.stdout[:500])
res2 = subprocess.run(["ls","-la","$WSP_ROOT","2>/dev/null"], capture_output=True, text=True)
print("cf dir:", res2.stdout[:300])
# try common absolute paths
for p in ["/work","/home","/tmp/work","$WSP_ROOT/wsp","$WSP_ROOT/users"]:
    print(p, "exists:", os.path.exists(p))
```

