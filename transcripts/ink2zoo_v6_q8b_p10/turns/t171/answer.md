```python
import json
# Look at zoo info to see adapter descriptions
print(type(ADAPTERS), len(ADAPTERS))
for a in ADAPTERS:
    print(a, '|', ZOO_INFO[a].get('description','')[:140])
```