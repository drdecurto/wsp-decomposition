```python
# Resolve exact tokenization at the missing-fact decision point: tokenize failing/OK needs responses + fwd_5 fact_missing tails
import json, collections, re, numpy as np
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
# find the code that built tf5_texts
import os
for k in range(95,172):
    p=f'{W}/.kq/code_{k}.py'
    if not os.path.exists(p): continue
    s=open(p).read()
    if 'tf5_texts' in s and 'dump' in s:
        print('=== builder code',k,'==='); print(s[:2500]); break
```