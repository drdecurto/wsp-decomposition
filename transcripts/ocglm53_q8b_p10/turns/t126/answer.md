```python
# Hypothesis: prior outputs contain the diagnostic history; scan them for key numbers/summaries (small ones are informative).
import os
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
outs=sorted([int(f.split('_')[1].split('.')[0]) for f in os.listdir(W+'/.kq') if f.startswith('out_')])
for i in outs:
    s=open(f'{W}/.kq/out_{i}.json').read()
    print(f'-- out_{i} ({len(s)}B):', s[:180].replace('\\n',' | '))
```