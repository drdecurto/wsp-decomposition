```python
# Read out_227..229 (fwd_6 decision analysis) - the most recent diagnostics
import json
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
for n in [227,228,229]:
    try:
        d=json.load(open(W+'/.kq/out_%d.json'%n))
        s=str(d.get('out'))
        print('='*25,'out_%d'%n, len(s))
        print(s[:4000])
    except Exception as e:
        print('out_%d ERR'%n, e)
```