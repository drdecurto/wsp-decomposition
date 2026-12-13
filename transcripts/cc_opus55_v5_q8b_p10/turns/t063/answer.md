```python
# cwd is the work folder; read notes and list files
print(WORK, PRACTICE)
print(open('notes.md').read()[-7000:])
print(sorted(os.listdir('.')))
```