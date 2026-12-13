```python
import sys
print('tf_loaded=', 'tensorflow' in sys.modules, 'absl=', 'absl' in sys.modules)
print([m for m in sys.modules if 'tensor' in m.lower()][:5])
```