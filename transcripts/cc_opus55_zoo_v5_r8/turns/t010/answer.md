```python
# Build dev / holdout splits by group_id (practice only, excluding 'units' view); sample 512 stratified dev prompts
import random
random.seed(0)
prac=[r for r in rows if r['split']=='practice' and r['view']!='units']
groups=sorted(set(r['group_id'] for r in prac)); random.shuffle(groups)
dev_g=set(groups[:len(groups)//2]); hold_g=set(groups[len(groups)//2:])
print(len(groups), collections.Counter(r['family'] for r in prac))
byid={r['id']:r for r in rows}
def sample(gset, n, seed, split='practice'):
    rnd=random.Random(seed); pool=[r for r in rows if r['split']==split and r['view']!='units' and (gset is None or r['group_id'] in gset)]
    cells=collections.defaultdict(list)
    for r in pool: cells[(r['language'],r['view'])].append(r)
    keys=sorted(cells); out=[]
    i=0
    while len(out)<n:
        k=keys[i%len(keys)]; c=cells[k]
        if c: out.append(c.pop(rnd.randrange(len(c)))['id'])
        i+=1
    return out
dev1=sample(dev_g,512,1); json.dump(dev1,open('dev1.json','w'))
print(collections.Counter(byid[i]['view'] for i in dev1), collections.Counter(byid[i]['family'] for i in dev1))
```