```python
# Review analysis outputs around code 57-104 to find consensus findings
import os
W = '$WSP_ROOT/wsp/runs/ink2zoo_v5_q8b_p10/work/.kq'
for i in [57,61,69,72,76,80,81,89,95,97,99]:
    of = f'{W}/out_{i}.json'
    if os.path.exists(of):
        print('='*16, 'out', i)
        print(open(of).read()[:2500])
```