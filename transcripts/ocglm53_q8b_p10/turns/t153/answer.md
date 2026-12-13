```python
import os, json
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work/.kq'
def get(n):
    d=json.load(open(W+f'/out_{n}.json'))
    return d.get('out') if isinstance(d,dict) else str(d)
for n in [51,52,124,125,127]:
    s=get(n)
    print('='*20, n, len(s))
    print(s[:3500])
```