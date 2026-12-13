```python
# Reconstruct the prompt-variant experiment results (A/B/C/D and E/H/F2) from saved outputs
import json
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
for i in [69,70,91,92]:
    s=json.load(open(f'{W}/.kq/out_{i}.json'))['out']
    print(f'===== out_{i} ====='); print(s[:2100]); print()
```