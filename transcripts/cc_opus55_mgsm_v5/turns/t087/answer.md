```python
# Sanity set: 128 of the tc512 rows to verify restored A+B reproduces pass7 edited outputs
json.dump(sel[:128],open('verify_ids.json','w'))
```