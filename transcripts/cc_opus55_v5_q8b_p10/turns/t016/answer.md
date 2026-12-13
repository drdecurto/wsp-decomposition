```python
# Build teacher-forced items: model's own response truncated right before first answer digit; label fraction vs decimal
import re
items=[];lab=[];meta=[]
for x in g1:
    s=x['response']
    m=re.search(r'"answer"\s*:\s*\{\s*"[^"]+"\s*:\s*"',s)
    if not m: continue
    rest=s[m.end():m.end()+40]; v=rest.split('"')[0]
    if '/' in v: l=1
    elif '.' in v: l=0
    elif re.fullmatch(r'-?\d+',v): l=2
    else: continue
    items.append({'id':x['id'],'completion':s[:m.end()]}); lab.append(l); meta.append((x['id'],x['family'],x['correct'],v))
print(len(items),collections.Counter(lab),collections.Counter((m[1],l) for m,l in zip(meta,lab)))
e=tok.encode(items[0]['completion']); print([tok.decode([t]) for t in e.ids[-6:]])
json.dump(items,open('tf_items1.json','w')); json.dump({'lab':lab,'meta':meta},open('tf_meta1.json','w'))
```