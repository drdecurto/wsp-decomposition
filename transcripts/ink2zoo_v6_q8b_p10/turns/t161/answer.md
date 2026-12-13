```python
import json
f='gen_2_original.jsonl'
with open(f) as fh:
    line=fh.readline()
d=json.loads(line)
print(list(d.keys()))
for k,v in d.items():
    s=str(v)
    print(k, ':', s[:200])
```