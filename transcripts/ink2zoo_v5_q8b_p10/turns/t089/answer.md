```python
# Check adapter tensors: names, shapes
import sys
sys.path.insert(0, "$WSP_ROOT/wsp")
# ADAPTERS is defined in advance per the task; check
try:
    print(type(ADAPTERS), len(ADAPTERS))
    print(list(ADAPTERS))
except NameError:
    print("ADAPTERS not defined")
```