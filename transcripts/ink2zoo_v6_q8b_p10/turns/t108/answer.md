```python
import json, os
work = "$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
kq = work + "/.kq"
for n in [46,47,48,49,50,51,52]:
    for f in [f"out_{n}.json"]:
        p = kq + "/" + f
        if os.path.exists(p):
            print("="*20, f, os.path.getsize(p))
            print(open(p).read()[:1500])
```