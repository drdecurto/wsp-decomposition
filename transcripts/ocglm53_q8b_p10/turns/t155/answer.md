```python
import os, json
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work/.kq'
d=json.load(open(W+'/out_97.json')); s=d['out'] if isinstance(d,dict) and 'out' in d else str(d)
print(len(s)); print(s)
```