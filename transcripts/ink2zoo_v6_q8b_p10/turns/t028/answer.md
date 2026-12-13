```python
import torch, numpy as np, collections, json
# Hypothesis: zoo adapters share a common "task" component; seeds differ by noise.
# Compute pairwise cosine similarity of flattened full deltas, and per-tensor SNR.
ts = adapter_tensors('v2_random')
deltas = {}
for ad in ADAPTERS:
    deltas[ad] = torch.cat([adapter_delta(ad, t).flatten() for t in ts]).double()
print('dim', deltas[ADAPTERS[0]].shape)
import itertools
ads = ADAPTERS
for a,b in itertools.combinations(ads, 2):
    v,w = deltas[a], deltas[b]
    cos = float((v@w)/ (v.norm()*w.norm()))
    if a.split('_')[0]!=b.split('_')[0]:
        pass
print('sample cosines:')
for a,b in [('v2_random','v2_random_s1'),('v2_random','v2_random_s2'),('v2_random','v2_mined'),('v2_random','v3_random'),('v2_random','v4c_8b_s1'),('v2_random','v2_translated'),('v2_random','v2_no_counterfactual'),('v3_random','v3_mined'),('v4c_8b_s1','v4c_8b_s2')]:
    v,w=deltas[a],deltas[b]
    print(a,b, round(float((v@w)/(v.norm()*w.norm())),3))
```