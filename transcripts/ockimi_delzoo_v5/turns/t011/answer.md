```python
# Hypothesis: seed-averaged low-rank updates contain a reproducible sparse component aligned with driving small gate weights to zero; quantify that alignment before editing.
import os, gc, numpy as np, torch, json, collections
os.makedirs(work+'/cache',exist_ok=True)
np.save(work+'/cache/gate_summary.npy',summary,allow_pickle=True)
# release 7GB original cache
wstats={a:{l:{'wfnorm':summary[a][l]['wfnorm']} for l in range(36)} for a in ADAPTERS[:1]}
del orig
gc.collect()
# Seed-group reproducibility at whole-layer and neuron-output level, processed layer by layer.
groups={'mined':['v2_mined','v2_mined_s1','v2_mined_s2'],'random':['v2_random','v2_random_s1','v2_random_s2'],'v4c':['v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']}
agree={}
for li,n in enumerate(gates):
    ds={g:torch.stack([adapter_delta(a,n).float() for a in aa]) for g,aa in groups.items()}
    agree[li]={}
    for g,d in ds.items():
        # cosine full update and neuron-wise update cosine between independent seeds
        flat=d.reshape(3,-1)
        cos12=float(torch.nn.functional.cosine_similarity(flat[0],flat[1],dim=0))
        rownorm=d.square().sum(-1).sqrt()
        mean=ds[g].mean(0)
        agree[li][g]={'cos':cos12,'mean_rownorm':mean.square().sum(1).sqrt().numpy().astype('float16'),'seed_rownorm':rownorm.mean(0).numpy().astype('float16')}
    if li in [0,8,15,22,24,29,35]: print('layer',li,{g:round(agree[li][g]['cos'],3) for g in groups},flush=True)
    del ds
np.save(work+'/cache/gate_agreement.npy',agree,allow_pickle=True)
print('mean full-matrix cosine',{g:round(np.mean([agree[l][g]['cos'] for l in range(36)]),3) for g in groups})
```