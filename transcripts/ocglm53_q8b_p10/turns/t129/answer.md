```python
# Hypothesis: outputs 95-97 contain the probe analysis at decision points (topk at value start, neuron activations by tag). Read them fully.
import os, json
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
for i in [95,96,97]:
    s=json.load(open(f'{W}/.kq/out_{i}.json'))['out']
    print(f'================ out_{i} ================')
    print(s[:4200])
```