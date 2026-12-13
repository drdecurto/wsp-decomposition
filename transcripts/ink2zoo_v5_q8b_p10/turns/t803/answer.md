```python
# Compute per-tensor consensus stats one adapter at a time, accumulating sums in float32 on disk
import numpy as np, json, time, gc
from safetensors import safe_open
Z = '$WSP_ROOT/wsp/zoo8b'
ads = ['v2_random','v2_random_s1','v2_random_s2','v2_mined','v2_mined_s1','v2_mined_s2','v2_translated','v2_no_counterfactual','v3_random','v3_mined','v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']
t0 = time.time()
# First pass: get tensor list and per-tensor norm for each adapter, save norms to json
norms = {}
for a in ads:
    norms[a] = {}
    with safe_open(f'{Z}/{a}.safetensors', framework='np') as h:
        keys = list(h.keys())
        A = {}; B = {}
        for k in keys:
            if k.endswith('.lora_A.weight'):
                A[k[:-len('.lora_A.weight')]] = k
            elif k.endswith('.lora_B.weight'):
                B[k[:-len('.lora_B.weight')]] = k
        for base in A:
            Av = h.get_tensor(A[base]).astype(np.float32)
            Bv = h.get_tensor(B[base]).astype(np.float32)
            # ||B A||_F^2 = sum((B^T B) * (A A^T)^T)
            nsq = float(((Bv.T @ Bv) * (Av @ Av.T).T).sum())
            norms[a][base.replace('base_model.model.model.','model.',1)] = (32.0/16.0)**2 * nsq  # scale = alpha/r = 2
    gc.collect()
    print(a, 'done', round(time.time()-t0,1),'s')
json.dump(norms, open('/tmp/adapter_norms.json','w'))
print('total', round(time.time()-t0,1),'s')
```