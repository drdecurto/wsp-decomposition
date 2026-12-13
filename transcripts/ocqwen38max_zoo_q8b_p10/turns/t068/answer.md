```python
# Hypothesis: understand the provided load/save_edit implementation to avoid path errors.
import inspect
try:
    print("load source:\n", inspect.getsource(load))
except Exception as e:
    print("load source fail", e)
try:
    print("load_original source:\n", inspect.getsource(load_original))
except Exception as e:
    print("load_original source fail", e)
try:
    print("save_edit source:\n", inspect.getsource(save_edit))
except Exception as e:
    print("save_edit source fail", e)

# print predefined globals likely
for k in sorted(globals().keys()):
    if not k.startswith('_'):
        print(k, type(globals()[k]).__name__)
```