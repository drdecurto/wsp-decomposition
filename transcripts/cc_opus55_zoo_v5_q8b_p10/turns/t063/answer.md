```python
# cwd is the work dir; inspect state
W='.'
print(sorted(os.listdir(W)))
print(open('edit_A.json').read()[:1500] if os.path.exists('edit_A.json') else 'no edit_A')
print(edited())
print(open('notes.md').read()[-1500:])
```