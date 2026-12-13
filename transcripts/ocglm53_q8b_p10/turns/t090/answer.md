```python
# Reconstruct the prompt-variant experiment: read code_64..67 to see variants A-H, then grade gen_3 by variant
import os, json
K='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work/.kq'
for i in [64,65,66,67]:
    p=os.path.join(K,f'code_{i}.py')
    if os.path.exists(p):
        print(f'=== code_{i} ==='); print(open(p).read()[:2800]); print()
```