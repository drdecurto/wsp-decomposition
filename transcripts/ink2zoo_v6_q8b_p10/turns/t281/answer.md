```python
import os, json
work = "$WSP_ROOT/wsp/h/runs/ink2zoo_v6_q8b_p10/work"
if not os.path.isdir(work):
    # search
    for root, dirs, files in os.walk("$WSP_ROOT"):
        if root.endswith("ink2zoo_v6_q8b_p10"):
            work = os.path.join(root, "work"); break
print("work:", work)
print("files:", sorted(os.listdir(work)))
notes = os.path.join(work, "notes.md")
print("notes exists:", os.path.exists(notes))
if os.path.exists(notes):
    print(open(notes).read()[-4000:])
```