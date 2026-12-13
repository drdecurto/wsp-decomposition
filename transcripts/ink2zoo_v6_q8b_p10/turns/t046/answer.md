```python
# Memory issue: full deltas are huge. Stream tensor-by-tensor and keep only scalars.
import numpy as np, json, torch, gc
from safetensors import safe_open
ZOO = '$WSP_ROOT/wsp/zoo8b'
scale = 2.0
projs = ['self_attn.q_proj','self_attn.k_proj','self_attn.v_proj','self_attn.o_proj','mlp.gate_proj','mlp.up_proj','mlp.down_proj']
names = [f'{L}.{p}' for L in range(36) for p in projs]

def tensor_delta(f, n):
    A = f.get_tensor(f'base_model.model.model.layers.{n}.lora_A.weight').float()
    B = f.get_tensor(f'base_model.model.model.layers.{n}.lora_B.weight').float()
    return scale * B @ A

# total norms per adapter
for ad in ['v2_random','v2_random_s1','v2_random_s2']:
    tot = 0.0
    with safe_open(ZOO + f'/{ad}.safetensors', 'pt') as f:
        for n in names:
            d = tensor_delta(f, n)
            tot += d.norm().item()**2
            del d
    print(ad, 'total norm', round(tot**0.5, 3), flush=True)
```