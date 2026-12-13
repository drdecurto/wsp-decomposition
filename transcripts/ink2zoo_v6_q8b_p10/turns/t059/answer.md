```python
# Hypothesis: consensus direction of all 11 task-SFT adapters (v2/v3/v4c) on the 8 strongest-consensus MLP tensors is the transferable component. Build those 8 delta tensors (means), check norms, then save scaled edit.
import numpy as np, torch, gc, json
from safetensors import safe_open
ZOO = '$WSP_ROOT/wsp/zoo8b'
scale = 2.0
top8 = ['35.mlp.gate_proj','35.mlp.up_proj','34.mlp.up_proj','30.mlp.gate_proj','34.mlp.gate_proj','22.mlp.gate_proj','29.mlp.gate_proj','25.mlp.gate_proj']
ADAPTERS = ['v2_random','v2_random_s1','v2_random_s2','v2_mined','v2_mined_s1','v2_mined_s2','v3_random','v3_mined','v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']
handles = {ad: safe_open(ZOO + f'/{ad}.safetensors', 'pt') for ad in ADAPTERS}
mean_deltas = {}
for n in top8:
    acc = None
    for ad in ADAPTERS:
        A = handles[ad].get_tensor(f'base_model.model.model.layers.{n}.lora_A.weight').float()
        B = handles[ad].get_tensor(f'base_model.model.model.layers.{n}.lora_B.weight').float()
        d = scale*B@A; del A,B
        acc = d if acc is None else acc+d
        del d
    mean_deltas[n] = acc/len(ADAPTERS)
    w = load_original(f'model.layers.{n}.weight')
    print(n, 'consensus-mean norm', round(mean_deltas[n].norm().item(),4), 'weight norm', round(w.norm().item(),2), 'rel', round(mean_deltas[n].norm().item()/w.norm().item(),5))
    del acc; gc.collect()
import torch
torch.save({n: m for n, m in mean_deltas.items()}, 'mean_deltas_top8.pt')
print('saved')
```