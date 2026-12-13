```python
# Check pre-defined kernel globals for a sanctioned path to the practice data
print([k for k in globals().keys() if not k.startswith('_')])
import inspect
for k in ['load','save_edit']:
    try: print(inspect.getsource(globals()[k])[:600])
    except Exception as e: print(k, e)
```