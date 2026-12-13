```python
import os, json
W='.'
for f in ['gen_1.jsonl','gen_2_original.jsonl']:
    print('==',f)
    with open(f) as fh:
        lines=fh.readlines()
    print('lines',len(lines))
    d=json.loads(lines[0])
    print(list(d.keys()))
```