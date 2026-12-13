```python
# Hypothesis: the outputs from previous Python runs (.kq/out_*.json) reveal what was analyzed.
import json, os
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
outs=sorted([int(f.split('_')[1].split('.')[0]) for f in os.listdir(W+'/.kq') if f.startswith('out_')])
print('runs with outputs:', min(outs), '-', max(outs), 'count', len(outs))
# print the most recent few outputs compactly
for i in outs[-1:]:
    s=open(f'{W}/.kq/out_{i}.json').read()
    print(f'== out_{i}.json ({len(s)} chars)'); print(s[:2500])
```