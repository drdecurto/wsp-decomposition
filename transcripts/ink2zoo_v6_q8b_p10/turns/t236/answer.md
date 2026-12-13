```python
# Analyze adapter consensus structure on the 8 edited tensors: per-adapter agreement and singular spectra
import torch, json
import numpy as np
names = json.load(open('tensor_names.json'))
edited_names = edited()
for full in edited_names:
    tn = full.replace('model.layers.','').replace('.weight','')
    deltas = {ad: adapter_delta(ad, full).float() for ad in ADAPTERS}
    mean_d = torch.stack(list(deltas.values())).mean(0)
    cos_to_mean = {ad: float(torch.nn.functional.cosine_similarity(deltas[ad].flatten(), mean_d.flatten(), dim=0)) for ad in ADAPTERS}
    # singular spectrum of mean delta
    U, S, Vh = torch.linalg.svd(mean_d, full_matrices=False)
    s2 = S**2
    total = float(s2.sum())
    cum = np.cumsum(s2.numpy())/total
    r16 = float(cum[15]); r32 = float(cum[31]); r64 = float(cum[63])
    stable_rank = float((S.sum()**0)*0 + (s2.sum()/ (S[0]**2)))
    print(tn, 'stable_rank=%.1f'%stable_rank, 'var%% r16=%.3f r32=%.3f r64=%.3f'%(r16,r32,r64))
    out = ', '.join('%s:%.3f'%(k,v) for k,v in sorted(cos_to_mean.items(), key=lambda kv: kv[1]))
    print('   cos to mean:', out)
```