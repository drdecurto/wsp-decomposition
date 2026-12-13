```python
# Recover prior session's planned analyses: read remaining out_*.json (40-67)
import os
K='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work/.kq'
for i in [40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67]:
    p=os.path.join(K,f'out_{i}.json')
    if os.path.exists(p):
        t=open(p).read()
        print(f'--- out_{i} ({len(t)}ch) ---')
        print(t[:1800])
        print()
```