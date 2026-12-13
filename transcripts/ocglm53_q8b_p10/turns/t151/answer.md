```python
import os, json
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work/.kq'
def get(n):
    d=json.load(open(W+f'/out_{n}.json'))
    return d.get('out') if isinstance(d,dict) else str(d)
s95=get(95); s96=get(96)
print('=== out_95 tail ==='); print(s95[2400:5600])
print('=== out_96 tail ==='); print(s96[2400:4300])
```