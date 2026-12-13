```python
import os, json
print(open('notes.md').read())
print('---')
print(json.load(open('$WSP_ROOT/wsp/practice_v2/stats.json')))
```