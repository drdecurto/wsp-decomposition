```python
# Recover kernel log 56-67
import os
K='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work/.kq'
for i in [56,57,58,59,60,61,62,63,64,65,66,67]:
    p=os.path.join(K,f'out_{i}.json')
    if os.path.exists(p):
        print(f'--- out_{i} ---')
        print(open(p).read()[:1400]); print()
```