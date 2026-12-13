```python
# Find prompts for variants; search all code for unquoted_null origin
import os, json, collections
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
hits=[k for k in range(1,171) if 'unquoted_null' in open(f'{W}/.kq/code_{k}.py').read()]
print('code with unquoted_null:',hits)
pv=json.load(open(W+'/pv_prompts.json'))
print('pv prompts n',len(pv))
seen=set()
m=json.load(open(W+'/pv_meta.json'))
for x,pr in zip(m,pv):
    v=x['v']
    if v in seen: continue
    seen.add(v)
    print('='*10,'variant',v)
    print(repr(pr[:1500]))
```