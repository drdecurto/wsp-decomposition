```python
# Key finding: prompt-level instructions change accuracy dramatically. Now understand WHERE decimal output comes from in weights.
# Check fwd_6 items: what were the 380 texts (vstart A/C pairs, facts margins, keypos margins, intpart)?
import json, os, collections
W='$GROUP/user/cf/wsp/runs/ocglm53_q8b_p10/work'
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
K=W+'/.kq'
# look for the code that built fwd_6 items in code_88..96
import re
for n in range(85,100):
    p=os.path.join(K,f'code_{n}.py')
    if os.path.exists(p):
        s=open(p,errors='replace').read()
        if 'fwd_6' in s or 'tf5' in s or 'vstart' in s:
            print('='*20,'code',n,'len',len(s)); print(s[:2600])
```