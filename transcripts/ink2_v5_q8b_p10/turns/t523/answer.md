```python
import json, os
import numpy as np
wd = os.getcwd()
# Load gen_1 results
rows = [json.loads(l) for l in open(wd + '/gen_1.jsonl')]
print(type(rows[0]), list(rows[0].keys()))
print(len(rows))
r = rows[0]
for k, v in r.items():
    s = str(v)
    print(k, ':', s[:400])
```