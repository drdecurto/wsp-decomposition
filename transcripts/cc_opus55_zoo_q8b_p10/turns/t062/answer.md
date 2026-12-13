```python
# Locate the work folder (relative path failed) and list kernel variables
print(os.getcwd())
for p in ['notes.md','work/notes.md','/work/notes.md']:
    print(p, os.path.exists(p))
print([k for k in globals().keys() if not k.startswith('_')][-80:])
```