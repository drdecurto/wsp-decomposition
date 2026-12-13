```python
import json, random, collections
base='$WSP_ROOT/wsp/practice_v2'
rows=[json.loads(l) for l in open(base+'/practice.jsonl')]
pr=[r for r in rows if r['split']=='practice']
print(len(pr))
random.seed(0)
# stratified sample by family x view
by=collections.defaultdict(list)
for r in pr: by[(r['family'],r['view'])].append(r)
sample=[]
for k,v in by.items():
    random.shuffle(v)
    sample+=v[:8]
print(len(sample))
ids=[r['id'] for r in sample]
with open('sample_ids.json','w') as f: json.dump(ids,f)
cnt=collections.Counter((r['family'],r['view']) for r in sample)
print(cnt)
```