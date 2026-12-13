```python
import os
work = "$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
codes = sorted([f for f in os.listdir(work + "/.kq") if f.startswith("code_")], key=lambda x: int(x.split("_")[1].split(".")[0]))
print(codes)
# print last few code files (last analysis steps)
for c in codes[-3:]:
    print("="*20, c)
    print(open(work + "/.kq/" + c).read()[:1500])
```