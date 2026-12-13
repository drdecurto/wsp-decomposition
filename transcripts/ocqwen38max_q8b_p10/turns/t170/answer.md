```python
# Hypothesis: kernel restarted and helper environment changed; inspect provided helpers and work/edited state before finalizing.
import inspect, os
print([x for x in dir() if not x.startswith('_')][:80])
try:
    print(inspect.getsource(load)[:2000])
except Exception as ex:
    print('load err', ex)
try:
    print(inspect.getsource(edited)[:1000])
except Exception as ex:
    print('edited err', ex)
try:
    print(inspect.getsource(save_edit)[:1500])
except Exception as ex:
    print('save_edit err', ex)
```