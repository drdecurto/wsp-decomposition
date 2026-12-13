```python
# Read out_227..231 fully: the fwd_6 per-tag decision analysis and the fixable-set quantification
import json
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
for n in range(222,232):
    try:
        d=json.load(open(W+'/.kq/out_%d.json'%n))
        s=str(d.get('out'))
        print('='*25,'out_%d'%n, len(s))
        print(s[:4200])
    except Exception as e:
        print('out_%d ERR'%n, e)
```