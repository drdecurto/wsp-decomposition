```python
# Test whether the adapters' common improvement is concentrated in a small set of tensors by measuring dense gold log-probability changes.
# Select a compact, balanced teacher-forced set covering families, views, and languages.
rng=random.Random(12345)
# use 256 practice rows, balanced family and view, with varied languages
pool=[r for r in tune if r['view']!='units']
by=collections.defaultdict(list)
for r in pool: by[(r['family'],r['view'])].append(r)
tf=[]
for k in sorted(by):
    rng.shuffle(by[k]); tf.extend(by[k][:5])
# fill/trim to 256
rng.shuffle(tf); tf=tf[:256]
items=[{'id':r['id'],'completion':'gold'} for r in tf]
json.dump(items,open('tf256_items.json','w'))
print('tf',len(items),collections.Counter(r['family'] for r in tf),collections.Counter(r['view'] for r in tf))
# Print available forward output dirs for orientation.
print('existing fwd dirs',glob.glob('fwd_*'))
```