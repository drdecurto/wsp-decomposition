```python
# Read the most recent analysis outputs (200-206) and fwd_5/fwd_6 metas fully
import json, os
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
K=W+'/.kq'
for n in [200,203,204,205,206]:
    p=os.path.join(K,f'out_{n}.json')
    if os.path.exists(p):
        print('='*20,n)
        print(open(p,errors='replace').read()[:3000])
for f in ['fwd_5/meta.json','fwd_6/meta.json']:
    print('='*20,f)
    print(open(os.path.join(W,f)).read()[:1500])
```