```python
# Pass 1: per-tensor consensus norm (sum of deltas across 8 task-SFT adapters), streaming, scalars only
import numpy as np, torch, gc, json
from safetensors import safe_open
ZOO = '$WSP_ROOT/wsp/zoo8b'
scale = 2.0
projs = ['self_attn.q_proj','self_attn.k_proj','self_attn.v_proj','self_attn.o_proj','mlp.gate_proj','mlp.up_proj','mlp.down_proj']
names = [f'{L}.{p}' for L in range(36) for p in projs]
ADAPTERS = ['v2_random','v2_random_s1','v2_random_s2','v2_mined','v2_mined_s1','v2_mined_s2','v3_random','v3_mined']
handles = {ad: safe_open(ZOO + f'/{ad}.safetensors', 'pt') for ad in ADAPTERS}
sum_norms = np.zeros(len(names))
mean_norms = np.zeros(len(names))
for i, n in enumerate(names):
    acc = None
    tot = 0.0
    for ad in ADAPTERS:
        f = handles[ad]
        A = f.get_tensor(f'base_model.model.model.layers.{n}.lora_A.weight').float()
        B = f.get_tensor(f'base_model.model.model.layers.{n}.lora_B.weight').float()
        d = scale * B @ A
        del A, B
        tot += d.norm().item()**2
        acc = d if acc is None else acc + d
        del d
    sum_norms[i] = acc.norm().item()
    mean_norms[i] = (tot/len(ADAPTERS))**0.5
    del acc; gc.collect()
    if i % 36 == 0: print('layer', i//7, flush=True)
np.save('consensus_sumnorms.npy', sum_norms)
np.save('consensus_meannorms.npy', mean_norms)
order = np.argsort(-sum_norms)
print('TOP 12 by consensus (sum) norm:')
for i in order[:12]:
    print(names[i], 'sum', round(sum_norms[i],3), 'avg_single', round(mean_norms[i],3))
total = (sum_norms**2).sum()**0.5
print('total consensus norm', round(total,3))
```