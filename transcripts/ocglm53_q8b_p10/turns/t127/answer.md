```python
# Hypothesis: outputs 53-113 contain the localization + edit history; print their heads.
import os
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
for i in range(53, 90):
    p=f'{W}/.kq/out_{i}.json'
    if not os.path.exists(p): continue
    s=open(p).read()
    print(f'-- out_{i} ({len(s)}B):', s[:230].replace('\\n',' | '))
```