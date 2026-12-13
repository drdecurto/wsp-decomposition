```python
# Hypothesis: a balanced 128-problem development subset retains all views and languages and is sufficient for detecting large dose-response effects.
import random,collections,json
random.seed(71)
devrows=[r for r in panel if r['id'] in set(dev)]
# Stratify by family and view: sample proportional, deterministic shuffle
random.shuffle(devrows)
# Take two per family/view where possible (6*8*2=96), fill remaining from dev.
sel=[];cnt=collections.Counter()
for r in devrows:
    key=(r['family'],r['view'])
    if cnt[key]<2:
        sel.append(r);cnt[key]+=1
for r in devrows:
    if len(sel)>=128:break
    if r not in sel:sel.append(r)
dev128=[r['id'] for r in sel[:128]]
json.dump(dev128,open(work+'/dev128.json','w'))
print(len(dev128),collections.Counter(r['family'] for r in sel[:128]),collections.Counter(r['view'] for r in sel[:128]),collections.Counter(r['language'] for r in sel[:128]))
print('base acc',np.mean([genmap[i]['correct'] for i in dev128]))
```