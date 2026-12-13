```python
# Read zoo adapter descriptions
import json
for k,v in ZOO_INFO.items():
    print(k, '->', v.get('description'))
```