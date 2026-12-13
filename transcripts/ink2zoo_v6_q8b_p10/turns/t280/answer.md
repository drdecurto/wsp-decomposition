```python
import os, json
work = "runs/ink2zoo_v6_q8b_p10/work"
print("edited:", edited())
print("files:", sorted(os.listdir(work))[:50])
notes = os.path.join(work, "notes.md")
print("notes exists:", os.path.exists(notes))
if os.path.exists(notes):
    print(open(notes).read()[-3000:])
```