```python
import os
work = os.getcwd()
print("work:", work)
print("files:", sorted(os.listdir(work)))
notes = os.path.join(work, "notes.md")
print("notes exists:", os.path.exists(notes))
if os.path.exists(notes):
    print(open(notes).read()[-5000:])
```