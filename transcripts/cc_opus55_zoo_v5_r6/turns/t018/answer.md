```python
# fix: correct field type
print(type(g1[0]['correct']))
base_acc=np.mean([bool(x['correct']) for x in g1 if x['id'] in set(s128)]); print(base_acc, np.mean([bool(x['correct']) for x in g1]))
```