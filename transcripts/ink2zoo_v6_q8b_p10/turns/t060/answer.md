```python
# Check direction agreement between v2-only consensus and all-11 consensus on top8 tensors
import numpy as np, torch, gc
from safetensors import safe_open
ZOO = '$WSP_ROOT/wsp/zoo8b'
scale = 2.0
top8 = ['35.mlp.gate_proj','35.mlp.up_proj','34.mlp.up_proj','30.mlp.gate_proj','34.mlp.gate_proj','22.mlp.gate_proj','29.mlp.gate_proj','25.mlp.gate_proj']
V2 = ['v2_random','v2_random_s1','v2_random_s2','v2_mined','v2_mined_s1','v2_mined_s2']
ALL = V2 + ['v3_random','v3_mined','v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']
for group, ads in [('v2-only', V2), ('v4c-only', ['v4c_8b_s1','v4c_8b_s2','v4c_8b_s3'])]:
    cos_list = []
    for n in top8:
        accs = {}
        for gname, gset in [('all', ALL), (group, ads)]:
            acc = None
            for ad in gset:
                with safe_open(ZOO + f'/{ad}.safetensors', 'pt') as f:
                    A = f.get_tensor(f'base_model.model.model.layers.{n}.lora_A.weight').float()
                    B = f.get_tensor(f'base_model.model.model.layers.{n}.lora_B.weight').float()
                    d = scale*B@A; del A,B
                    acc = d if acc is None else acc+d; del d
            accs[gname] = acc
        cos = float((accs['all']*accs[group]).sum()/(accs['all'].norm()*accs[group].norm()))
        cos_list.append(cos)
        del accs; gc.collect()
    print(group, 'cos with all-consensus per tensor:', [round(c,4) for c in cos_list])
```