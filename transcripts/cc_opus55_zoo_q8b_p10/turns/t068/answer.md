```python
# Build sweep set: 128 held-out-group ids, not used for fitting
sp=json.load(open('split.json')); print({k:(len(v) if hasattr(v,'__len__') else v) for k,v in sp.items()} if isinstance(sp,dict) else len(sp))
print({k:str(v[:3]) for k,v in sp.items()} if isinstance(sp,dict) else sp[:3])
```