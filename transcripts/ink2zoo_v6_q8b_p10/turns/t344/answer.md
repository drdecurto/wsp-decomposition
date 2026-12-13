```python
import json
fresh=json.load(open('fresh_ids.json'))
json.dump(fresh[:128], open('sweep2_ids.json','w'))
print(len(fresh[:128]), fresh[:4])
```