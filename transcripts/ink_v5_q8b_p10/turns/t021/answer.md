```python
# Inspect token ids for key tokens
for s in ["/", "6050", "37", "163", ".", "5", "\"", "{}", "speed", "facts"]:
    ids = tok.encode(s).ids
    print(s, ids)
```