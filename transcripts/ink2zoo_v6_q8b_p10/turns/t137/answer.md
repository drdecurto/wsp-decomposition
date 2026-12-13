```python
import json
n=0;c=0;fails={}
for line in open('gen_1.jsonl'):
    r=json.loads(line); n+=1; c+=r.get('correct',False)
    f=r.get('failure')
    if f: fails[f]=fails.get(f,0)+1
print('gen_1', f'{c}/{n} = {c/n*100:.1f}%', fails)
# How many problems and which ids
ids = set()
for line in open('gen_1.jsonl'):
    ids.add(json.loads(line)['id'])
print('n problems', len(ids))
```