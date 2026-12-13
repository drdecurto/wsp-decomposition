```python
print(ti.shape, tl.shape, json.load(open(f'{fd}/meta.json')).keys() if os.path.exists(f'{fd}/meta.json') else None)
```