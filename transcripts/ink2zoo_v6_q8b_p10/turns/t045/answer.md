```python
# Out of memory building all deltas at once. Compute norms and Grams streaming per adapter instead.
import numpy as np, json, torch, gc
from safetensors import safe_open
ZOO = '$WSP_ROOT/wsp/zoo8b'
scale = 2.0
projs = ['self_attn.q_proj','self_attn.k_proj','self_attn.v_proj','self_attn.o_proj','mlp.gate_proj','mlp.up_proj','mlp.down_proj']
names = [f'{L}.{p}' for L in range(36) for p in projs]

def adapter_deltas(ad):
    ds = []
    with safe_open(ZOO + f'/{ad}.safetensors', 'pt') as f:
        for n in names:
            A = f.get_tensor(f'base_model.model.model.layers.{n}.lora_A.weight').float()
            B = f.get_tensor(f'base_model.model.model.layers.{n}.lora_B.weight').float()
            ds.append((scale * B @ A))
            del A, B
    return ds

# just v2 seeds
for ad in ['v2_random','v2_random_s1','v2_random_s2']:
    ds = adapter_deltas(ad)
    tot = np.sqrt(sum(d.norm().item()**2 for d in ds))
    print(ad, 'total norm', round(tot,3), flush=True)
    if ad == 'v2_random':
        ref = [d.clone() for d in ds]
    else:
        dot = sum(float((d*r).sum()) for d,r in zip(ds, ref))
        n1 = np.sqrt(sum(d.norm().item()**2 for d in ds))
        n2 = np.sqrt(sum(r.norm().item()**2 for r in ref))
        print('cos vs v2_random', round(dot/(n1*n2),4))
    del ds; gc.collect()
```