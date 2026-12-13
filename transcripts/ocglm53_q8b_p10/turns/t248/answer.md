```python
# Read remaining analysis outputs (97-99) and locate fwd_6 items/tags files
import json, os, glob
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
K=W+'/.kq'
for n in [97,98,99]:
    p=os.path.join(K,f'out_{n}.json')
    if os.path.exists(p):
        print('='*25,'out',n)
        print(open(p,errors='replace').read()[:5000])
print('='*25,'tf6-ish files')
for f in sorted(glob.glob(W+'/tf*')): print(' ',f, os.path.getsize(f))
```