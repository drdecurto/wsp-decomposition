```python
import os, json
work = "$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
print(os.listdir(work))
for f in ["notes.md"]:
    p = os.path.join(work, f)
    if os.path.exists(p):
        print(open(p).read()[-3000:])
```