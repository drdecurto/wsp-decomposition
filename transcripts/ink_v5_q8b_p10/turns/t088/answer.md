```python
print("type edited:", type(edited) if 'edited' in globals() else 'missing')
print("edited value:", edited if isinstance(edited, list) else None)
# check available functions
for k in ['save_edit','load','load_original','drop_edit']:
    print(k, type(globals().get(k)), globals().get(k, None) is not None)
```