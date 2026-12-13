```python
# Find tf5 builder code anywhere
import os
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
for k in range(1,172):
    p=f'{W}/.kq/code_{k}.py'
    if not os.path.exists(p): continue
    s=open(p).read()
    if 'tf5' in s:
        print('=== code',k,'==='); print(s[:2600]); print()
        if k>120: break
```