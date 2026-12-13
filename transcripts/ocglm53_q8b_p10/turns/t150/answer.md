```python
import os, re, json
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work/.kq'
def show(n, maxlen=2600):
    try:
        d=json.load(open(W+f'/out_{n}.json'))
    except Exception as e:
        print(n,'ERR',e); return
    s=d.get('out') if isinstance(d,dict) else str(d)
    print('='*15, n, len(s))
    print(s[:maxlen])
for n in [91,92,95,96,97]:
    show(n)
```