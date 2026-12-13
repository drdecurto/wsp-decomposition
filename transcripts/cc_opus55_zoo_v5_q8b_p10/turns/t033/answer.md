```python
# Read notes and list work folder using absolute path
os.chdir(WORK)
print(open('notes.md').read()[-3500:])
print(sorted(os.listdir('.')))
print(os.listdir(PRACTICE))
```