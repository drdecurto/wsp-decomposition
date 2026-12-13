```python
# Inspect global names for edit-related functions vs variables
for k in ["save_edit","load","load_original","edited","drop_edit","NAMES","CONFIG","tok"]:
    v = globals().get(k)
    t = type(v).__name__
    is_func = callable(v) and not isinstance(v, type)
    print(f"{k}: type={t}, callable={is_func}, repr={str(v)[:120] if v is not None else 'None'}")
```