```python
# Inspect current state using relative path
import os, json
W = "runs/ink2zoo_v6_q8b_p10/work"
print(os.getcwd())
print(os.listdir(W) if os.path.exists(W) else "missing")
notes = os.path.join(W, "notes.md")
if os.path.exists(notes):
    txt = open(notes).read()
    print("=== NOTES (last 4000 chars) ===")
    print(txt[-4000:])
else:
    print("NO NOTES")
print("=== edited() ===")
try:
    print(edited())
except Exception as e:
    print("err", e)
```