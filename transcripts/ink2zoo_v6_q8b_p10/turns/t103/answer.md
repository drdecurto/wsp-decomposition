```python
import os
work = "$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
codes = sorted([f for f in os.listdir(work + "/.kq") if f.startswith("code_")], key=lambda x: int(x.split("_")[1].split(".")[0]))
for c in codes:
    src = open(work + "/.kq/" + c).read()
    # print first line (hypothesis) and size
    first = src.strip().splitlines()[0] if src.strip() else ""
    print(c, len(src), first[:110])
```