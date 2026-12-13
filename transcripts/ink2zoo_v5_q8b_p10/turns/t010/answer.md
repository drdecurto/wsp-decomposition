```python
# Explore practice data distribution and gold response structure
import json, collections, random
base='$WSP_ROOT'
p=base+'/wsp/practice_v2/practice.jsonl'
rows=[]
with open(p) as f:
    for line in f:
        rows.append(json.loads(line))
print(len(rows))
pr=[r for r in rows if r['split']=='practice']
tc=[r for r in rows if r['split']=='transfer_check']
print(len(pr), len(tc))
print(collections.Counter(r['family'] for r in pr))
print(collections.Counter(r['view'] for r in pr))
print(collections.Counter(r['language'] for r in pr))
# check gold response parse
r=pr[0]
print(r['gold_response'])
# prompt example with missing fact (boundary)
for r in pr:
    if r['view']=='boundary':
        print(json.dumps(r['prompt'],ensure_ascii=False)[:2000])
        print(r['world'])
        print(r['gold_response'])
        break
```