```python
import json
work = "$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
out = open(work + "/.kq/out_71.json").read()
print(out[-1500:])
```