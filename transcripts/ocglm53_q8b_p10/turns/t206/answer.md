```python
# Find prompts for variants; search all code for unquoted_null origin (robust to missing files)
import os, json, collections
W='$GROUP/group'[:0] or '$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
hits=[]
for k in range(1,171):
    p=f'{W}/.kq/code_{k}.py'
    if not os.path.exists(p): continue
    if 'unquoted_null' in open(p).read(): hits.append(k)
print('code with unquoted_null:',hits)
pv=json.load(open(W+'/pv_prompts.json'))
print('pv prompts n',len(pv))
m=json.load(open(W+'/pv_meta.json'))
seen=set()
for x,pr in zip(m,pv):
    v=x['v']
    if v in seen: continue
    seen.add(v)
    print('='*10,'variant',v)
    print(repr(pr[:1600]))
```