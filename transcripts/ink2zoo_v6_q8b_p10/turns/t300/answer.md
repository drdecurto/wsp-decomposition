```python
# hypothesis: load_original fails due to some internal issue; inspect its behavior on a small tensor
import inspect
print(inspect.getsource(load_original))
```