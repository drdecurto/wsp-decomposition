```python
# Recover more prior findings from the kernel log (out_30..out_67)
import os
K='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work/.kq'
for f in ['out_30.json','out_31.json','out_32.json','out_34.json','out_36.json','out_37.json','out_38.json','out_39.json']:
    p=os.path.join(K,f)
    if os.path.exists(p):
        print('='*18,f,'='*18)
        print(open(p).read()[:2600]); print()
```