```python
# Read the most informative recent outputs: out_84 (taxonomy), out_85/86 (decision margins), out_91 (variant acc)
import json, glob
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
for n in [84,85,86,91,92]:
    d=json.load(open(W+'/.kq/out_%d.json'%n))
    print('='*25, 'out_%d'%n)
    print(str(d.get('out'))[:3500])
```