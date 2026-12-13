```python
import json, os
work = "$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
kq = work + "/.kq"
for c in ["code_42.py","code_43.py"]:
    print("="*30, c)
    print(open(kq + "/" + c).read())
for n in [42,43,53,61,62,65,70,71]:
    p = kq + f"/out_{n}.json"
    if os.path.exists(p):
        print("="*20, n, os.path.getsize(p))
        print(open(p).read()[:1200])
```