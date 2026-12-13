```python
# Hypothesis: cross-adapter consensus identifies task-critical tensors. Compute per-tensor cosine across seeds/recipes with numpy (memory-safe)
import numpy as np, json, time
from safetensors import safe_open
Z = '$WSP_ROOT/wsp/zoo8b'
ads = ['v2_random','v2_random_s1','v2_random_s2','v2_mined','v2_mined_s1','v2_mined_s2','v2_translated','v2_no_counterfactual','v3_random','v3_mined','v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']
t0=time.time()
F = {}  # ads[a][tensor] = (B,A,scale)
for a in ads:
    F[a] = {}
    with safe_open(f'{Z}/{a}.safetensors', framework='np') as h:
        keys = list(h.keys())
        for k in keys:
            if k.endswith('.lora_A.weight'):
                base = k[:-len('.lora_A.weight')]
                base = base.replace('base_model.model.model.','model.',1)
                F[a].setdefault(base, {})['A'] = h.get_tensor(k).astype(np.float32)
            elif k.endswith('.lora_B.weight'):
                base = k[:-len('.lora_B.weight')]
                base = base.replace('base_model.model.model.','model.',1)
                F[a].setdefault(base, {})['B'] = h.get_tensor(k).astype(np.float32)
    print(a, len(F[a]), round(time.time()-t0,1),'s')
print('total', round(time.time()-t0,1),'s')
import pickle
with open('/tmp/factors.pkl','wb') as f:
    pickle.dump(F, f, protocol=4)
```