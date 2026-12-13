```python
# cwd is the work folder; list contents, notes tail, and check practice_v2 availability
W='.'
print(WORK, PRACTICE)
print(sorted(os.listdir('.')))
print(open('notes.md').read()[-1500:])
print(os.path.exists('$WSP_ROOT/wsp/practice_v2/practice.jsonl'))
print(edited())
```