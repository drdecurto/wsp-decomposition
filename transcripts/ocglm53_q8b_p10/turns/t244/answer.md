```python
# What are variants B, C, D? Compare prompts across variants for one id
import json, os, difflib
W='$GROUP/user/cf/wsp/runs/ocglm53_q8b_p10/work'
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
meta=json.load(open(W+'/pv_meta.json')); prompts=json.load(open(W+'/pv_prompts.json'))
ids=[m['id'] for m in meta]; vs=[m['v'] for m in meta]
from collections import defaultdict
byid=defaultdict(dict)
for i,p in zip(ids,prompts):
    byid[i][vs[i]]=p  # careful alignment
# fix: prompts[i] corresponds to meta[i]
byid=defaultdict(dict)
for m,p in zip(meta,prompts): byid[m['id']][m['v']]=p
i0=list(byid)[0]
print('id',i0,'variants',sorted(byid[i0]))
base=byid[i0]['A']
for v in sorted(byid[i0]):
    p=byid[i0][v]
    if v=='A': print('A tail:',p[-150:]); continue
    # find added text
    sm=difflib.SequenceMatcher(None, base, p)
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag=='insert' or tag=='replace':
            print(v,'adds:',repr(p[j1:j2][:200]))
```