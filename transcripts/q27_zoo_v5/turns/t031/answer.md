

```python
# State inventory: work dir contents, full notes tail, current edit stats (norms), gen/fwd files, any build/selection files.
import os, json, glob, numpy as np
WORK = "$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
print("== work top ==")
for f in sorted(os.listdir(WORK)):
    p = os.path.join(WORK, f)
    print(f, "DIR" if os.path.isdir(p) else f"{os.path.getsize(p)}B")
notes = open(os.path.join(WORK, "notes.md")).read()
print("\n== notes len", len(notes))
print(notes[:5000])
```