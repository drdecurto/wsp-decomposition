```python
# Recover prior session's analyses 48-67 from kernel log
import os
K='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work/.kq'
for i in [48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67]:
    p=os.path.join(K,f'out_{i}.json')
    if os.path.exists(p):
        t=open(p).read()
        print(f'--- out_{i} ---')
        print(t[:1500])
        print()
```