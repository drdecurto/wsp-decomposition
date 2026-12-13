```python
# Check tok is available
print("tok type:", type(tok))
# Get token ids for a fraction vs decimal snippet
snippets = ["6050/37", "163.5135135135135", "\"6050/37\"", "\"163.513"]
for s in snippets:
    ids = tok.encode(s).ids
    print(s, ids[:10], "len", len(ids))
```