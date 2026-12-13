```python
# cwd is already the work folder; list its contents and read notes
import os
print(os.getcwd())
print(sorted(os.listdir(".")))
if os.path.exists("notes.md"):
    txt = open("notes.md").read()
    print("=== NOTES (last 5000 chars) ===")
    print(txt[-5000:])
else:
    print("NO NOTES")
```