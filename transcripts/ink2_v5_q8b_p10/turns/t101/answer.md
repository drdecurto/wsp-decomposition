```python
# Load first generation outputs and summarize failure modes precisely.
import json, glob, os, collections, math, re, random
base='.'
print(os.listdir(base))
path='gen_1.jsonl'
rows=[]
with open(path) as f:
    for line in f:
        if line.strip(): rows.append(json.loads(line))
print('rows', len(rows))
print('keys', rows[0].keys())
# print one row truncated
for r in rows[:1]:
    for k,v in r.items():
        s=str(v)
        print(k, ':', s[:500])
```