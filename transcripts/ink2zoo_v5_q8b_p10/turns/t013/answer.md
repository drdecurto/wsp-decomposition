```python
# Use the actual work folder path
import json, random, collections, os
work='$WSP_ROOT/wsp/runs/ink2zoo_v5_q8b_p10/work'
os.makedirs(work, exist_ok=True)
base='$WSP_ROOT'
p=base+'/wsp/practice_v2/practice.jsonl'
rows=[json.loads(l) for l in open(p)]
pr=[r for r in rows if r['split']=='practice']
random.seed(0)
random.shuffle(pr)
sample=pr[:512]
with open(work+'/diag_ids.json','w') as f:
    json.dump([r['id'] for r in sample], f)
print(work, len(sample), collections.Counter(r['view'] for r in sample))
print(os.listdir(work))
```