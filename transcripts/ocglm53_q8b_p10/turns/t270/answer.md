```python
# Read recent outputs 216-231 to recover the latest findings (fwd_5/fwd_6 margins, neuron candidates, fixable sets)
import json
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
for n in range(216,232):
    try:
        d=json.load(open(W+'/.kq/out_%d.json'%n))
        s=str(d.get('out'))
        print('='*25,'out_%d'%n, len(s))
        print(s[:2600])
    except Exception as e:
        print('out_%d ERR'%n, e)
```