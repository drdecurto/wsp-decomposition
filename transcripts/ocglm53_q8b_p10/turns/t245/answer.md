```python
# What are variants B, C, D? Compare prompts across variants for one id (prompts may be lists of messages)
import json, os, difflib
from collections import defaultdict
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
meta=json.load(open(W+'/pv_meta.json')); prompts=json.load(open(W+'/pv_prompts.json'))
byid=defaultdict(dict)
for m,p in zip(meta,prompts): byid[m['id']][m['v']]=p
i0=list(byid)[0]
print('id',i0,'variants',sorted(byid[i0]), 'type', type(byid[i0]['A']))
def get_user(p):
    if isinstance(p,list): return [m['content'] for m in p if m.get('role')=='user'][0]
    return p
byidU={i:{v:get_user(p) for v,p in d.items()} for i,d in byid.items()}
i0=list(byidU)[0]
base=byidU[i0]['A']
print('A tail:',repr(base[-160:]))
for v in sorted(byidU[i0]):
    p=byidU[i0][v]
    if v=='A': continue
    sm=difflib.SequenceMatcher(None, base, p)
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag in ('insert','replace'):
            print(v,'adds:',repr(p[j1:j2][:200]))
```