```python
# Analyze zoo adapter deltas: shapes, norms, cross-seed alignment
import json, os, math, itertools, collections
import numpy as np, torch
base='$WSP_ROOT'
work=base+'/wsp/runs/ink2zoo_v5_q8b_p10/work'
# list adapters and tensors from one adapter
ads=ADAPTERS
print('adapters', ads)
for a in ['v2_random','v2_mined','v3_mined','v4c_8b_s1']:
    ts=adapter_tensors(a)
    print(a, len(ts), ts[:5])
# use v2_random tensor list
ts=adapter_tensors('v2_random')
print('n tensors', len(ts))
print(sorted(set(x.split('.')[-2]+'.'+x.split('.')[-1] for x in ts)))
# shapes
shapes={}
for t in ts:
    B,A,scale=adapter_factors('v2_random', t)
    shapes[t]=(B.shape, A.shape, scale)
print(list(shapes.items())[:3])
# compute Frobenius norms of deltas per adapter for each tensor type
norms={a:{} for a in ads}
for a in ads:
    for t in ts:
        d=adapter_delta(a,t)  # might be large; 36*... too big? compute in chunks? Let's check memory
        norms[a][t]=float(d.norm())
np.save('/tmp/norms.npy', np.array([[norms[a][t] for t in ts] for a in ads]))
print('done norms')
```