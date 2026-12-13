```python
# Hypothesis: the dominant fixable failure is the model not emitting exact 'p/q' rationals. The SFT zoo (worked JSON responses) presumably fixes this. Check how v2 adapters format: can't see training data, but v2 is described as worked JSON responses. A cheap strong edit: add consensus delta of task adapters. But we have max 8 tensors. Let's examine per-layer consensus to pick 8 tensor slots.
import numpy as np, json
names = json.load(open('tensor_names.json'))
sum_norms = np.load('consensus_sumnorms.npy')
# aggregate by layer and proj type
from collections import defaultdict
by = defaultdict(float)
for n, s in zip(names, sum_norms):
    by[n] = s
layer_score = defaultdict(float)
for n, s in zip(names, sum_norms):
    L = int(n.split('.')[0])
    layer_score[L] += s**2
for L in sorted(layer_score):
    print(L, round(layer_score[L]**0.5, 2))
```