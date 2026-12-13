```python
import json, os
print([f for f in os.listdir('.') if 'ids' in f or 'sample' in f or 'sweep' in f])
```