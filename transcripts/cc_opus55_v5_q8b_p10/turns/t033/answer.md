```python
# Recover state: list files, notes tail, key vars
print(WORK, PRACTICE)
print(sorted(os.listdir('.')))
print(open('notes.md').read()[-2500:])
print(type(H), getattr(H,'shape',None), type(d), getattr(d,'shape',None), type(proj), L if not hasattr(L,'__len__') else len(L))
```