```python
# Review key analysis code around index 20-60 to recover prior findings
import os
W = '$WSP_ROOT/wsp/runs/ink2zoo_v5_q8b_p10/work/.kq'
for i in [16,17,18,19,20,22,23,27,30,36,42,46,48,50,53,57,61]:
    cf = f'{W}/code_{i}.py'
    if os.path.exists(cf):
        print('='*16, 'code', i)
        print(open(cf).read()[:1200])
```