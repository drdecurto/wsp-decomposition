```python
# Hypothesis: PRACTICE rows have different structure; inspect and fix.
import json, collections
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
if isinstance(PRACTICE, dict):
    PRACTICE=list(PRACTICE.values())
print(type(PRACTICE), len(PRACTICE))
r=PRACTICE[0]
print({k: (str(v)[:150] if k!='prompt' else str(v)[:150]) for k,v in r.items()})
```