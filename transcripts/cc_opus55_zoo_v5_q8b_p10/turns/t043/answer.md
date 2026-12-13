```python
# Build TF pass 4: decision position (after '{\n  "') vs control positions (other key starts & random points), collect late-layer acts
import random
random.seed(0)
evalset=set(ids)
pool=[r for r in P if r['family'] in('rate','energy','affine','product') and r['id'] not in evalset]
dec=random.sample(pool,256)
items=[{'id':r['id'],'completion':'{\n  "'} for r in dec]
ctrl=[]
for src in (g3,o):
    for x in random.sample(src,128):
        s=x['response']
        keypos=[m.end() for m in re.finditer(r',\n\s*"', s)]
        rp=random.randint(5,max(6,len(s)-1))
        cuts=random.sample(keypos,min(1,len(keypos)))+[rp]
        for c in cuts: ctrl.append({'id':x['id'],'completion':s[:c],'kind':'key' if c in keypos else 'rand'})
ctrl=ctrl[:256]
print(len(items),len(ctrl),Counter(c['kind'] for c in ctrl))
allitems=items+[{'id':c['id'],'completion':c['completion']} for c in ctrl]
json.dump(allitems,open('tf4_items.json','w')); json.dump({'dec':[r['id'] for r in dec],'ctrl':ctrl},open('tf4_meta.json','w'))
```