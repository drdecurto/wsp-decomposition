```python
# Hypothesis: seed adapters share a common task subspace; measure per-tensor delta norms and cross-seed cosine.
import numpy as np, json, torch
from safetensors import safe_open
ZOO = '$WSP_ROOT/wsp/zoo8b'
alpha, r = 32, 16
scale = alpha / r

def load_delta(adapter, lname):
    with safe_open(ZOO + f'/{adapter}.safetensors', 'pt') as f:
        A = f.get_tensor(f'base_model.model.model.layers.{lname}.lora_A.weight').float()
        B = f.get_tensor(f'base_model.model.model.layers.{lname}.lora_B.weight').float()
    return scale * B @ A

# Build list of projection names
projs = ['self_attn.q_proj','self_attn.k_proj','self_attn.v_proj','self_attn.o_proj','mlp.gate_proj','mlp.up_proj','mlp.down_proj']
names = [f'{L}.{p}' for L in range(36) for p in projs]
print(len(names))
A_list = [f'base_model.model.model.layers.{n}.lora_A.weight' for n in names]
deltas = {}
for ad in ['v2_random','v2_random_s1','v2_random_s2','v2_mined','v3_mined','v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']:
    ds = []
    with safe_open(ZOO + f'/{ad}.safetensors', 'pt') as f:
        for n in names:
            A = f.get_tensor(f'base_model.model.model.layers.{n}.lora_A.weight').float()
            B = f.get_tensor(f'base_model.model.model.layers.{n}.lora_B.weight').float()
            ds.append(scale * B @ A)
    deltas[ad] = ds
    print(ad, 'done', flush=True)
norms = {ad: np.array([d.norm().item() for d in ds]) for ad, ds in deltas.items()}
for ad in deltas: print(ad, 'total norm', np.linalg.norm(norms[ad]).round(3), 'mean', norms[ad].mean().round(4))
np.save('/tmp/names.npy', np.array(names))
```