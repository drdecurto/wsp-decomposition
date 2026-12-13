```python
# .kq is the kernel log: out_*.json hold my earlier findings. Read the big informative ones.
import os, json
K='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work/.kq'
for f in ['out_9.json','out_10.json','out_13.json','out_15.json','out_16.json','out_20.json','out_32.json','out_33.json','out_35.json','out_38.json','out_40.json','out_41.json']:
    p=os.path.join(K,f)
    if os.path.exists(p):
        t=open(p).read()
        print('='*20,f,'='*20)
        print(t[:3200])
        print()
```