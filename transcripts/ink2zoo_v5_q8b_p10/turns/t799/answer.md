```python
# Read the answer-format analysis output from the earlier session
import os
W = '$WSP_ROOT/wsp/runs/ink2zoo_v5_q8b_p10/work/.kq'
for i in [17]:
    print(open(f'{W}/out_{i}.json').read()[:4000])
```