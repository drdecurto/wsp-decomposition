```python
import os, re, json
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work/.kq'
def show(n, maxlen=3000):
    try:
        d=json.load(open(W+f'/out_{n}.json'))
    except Exception as e:
        print(n,'ERR',e); return
    s=json.dumps(d, ensure_ascii=False)
    print('='*15, n, len(s))
    print(s[:maxlen])
for n in [119,120,121,122,123]:
    show(n)
```