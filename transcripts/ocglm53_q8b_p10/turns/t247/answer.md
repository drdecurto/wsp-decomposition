```python
# Read full output of pass-5 analysis (code 95) - the margin analysis conclusions
import json, os
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
K=W+'/.kq'
for n in [95,96,97,98,99]:
    p=os.path.join(K,f'out_{n}.json')
    if os.path.exists(p):
        print('='*25,'out',n)
        print(open(p,errors='replace').read()[:6000])
```