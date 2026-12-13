```python
# Build a stratified random sample of practice ids for diagnosis generation
import json, random, collections
random.seed(0)
base='$WSP_ROOT'
p=base+'/wsp/practice_v2/practice.jsonl'
rows=[json.loads(l) for l in open(p)]
pr=[r for r in rows if r['split']=='practice']
# stratify by view x language maybe
by=collections.defaultdict(list)
for r in pr:
    by[(r['view'],)].append(r)
# simply random sample 512
random.shuffle(pr)
sample=pr[:512]
with open(base+'/runs/ink2zoo_v5_q8b_p10/work/diag_ids.json','w') as f:
    json.dump([r['id'] for r in sample], f)
print(len(sample), collections.Counter(r['view'] for r in sample))
print(collections.Counter(r['family'] for r in sample))
print(collections.Counter(r['language'] for r in sample))
```