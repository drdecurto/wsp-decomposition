```python
# Review recent exploration code and outputs (around index 105-120)
import os
W = '$WSP_ROOT/wsp/runs/ink2zoo_v5_q8b_p10/work/.kq'
for i in range(105, 121):
    cf, of = f'{W}/code_{i}.py', f'{W}/out_{i}.json'
    if os.path.exists(cf):
        print('='*20, 'code', i)
        print(open(cf).read()[:600])
        if os.path.exists(of):
            print('-'*10, 'out', i)
            print(open(of).read()[:800])
```