```python
# Read notes and list work files; check what PRACTICE points to
print('PRACTICE:', PRACTICE, '| WORK:', WORK)
print(sorted(os.listdir('.')))
print(open('notes.md').read()[-3000:])
print(df.shape, df['split'].value_counts().to_dict() if 'split' in df else '', df['family'].value_counts().to_dict())
```