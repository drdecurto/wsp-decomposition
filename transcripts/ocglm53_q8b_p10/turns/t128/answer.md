```python
# Hypothesis: outputs 90-113 hold the most recent (and most advanced) state: localization and candidate edits.
import os
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
for i in range(90, 115):
    p=f'{W}/.kq/out_{i}.json'
    if not os.path.exists(p): continue
    s=open(p).read()
    print(f'-- out_{i} ({len(s)}B):', s[:400].replace('\\n',' | '))
```