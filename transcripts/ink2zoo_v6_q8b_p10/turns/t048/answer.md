```python
# Hypothesis: zoo seed adapters share a task subspace; per-tensor cross-seed agreement will reveal which of the 252 adapted projections carry the transferable signal. Compute streaming scalars only.
import numpy as np, torch, gc, json
from safetensors import safe_open
ZOO = '$WSP_ROOT/wsp/zoo8b'
scale = 2.0
projs = ['self_attn.q_proj','self_attn.k_proj','self_attn.v_proj','self_attn.o_proj','mlp.gate_proj','mlp.up_proj','mlp.down_proj']
names = [f'{L}.{p}' for L in range(36) for p in projs]
stats = []
for n in names:
    ads = ['v2_random','v2_random_s1','v2_random_s2']
    ds = []
    with safe_open(ZOO + f'/{ads[0]}.safetensors', 'pt') as f:
        A = f.get_tensor(f'base_model.model.model.layers.{n}.lora_A.weight').float(); B = f.get_tensor(f'base_model.model.model.layers.{n}.lora_B.weight').float(); ds.append(scale*B@A); del A,B
    with safe_open(ZOO + f'/{ads[1]}.safetensors', 'pt') as f:
        A = f.get_tensor(f'base_model.model.model.layers.{n}.lora_A.weight').float(); B = f.get_tensor(f'base_model.model.model.layers.{n}.lora_B.weight').float(); ds.append(scale*B@A); del A,B
    with safe_open(ZOO + f'/{ads[2]}.safetensors', 'pt') as f:
        A = f.get_tensor(f'base_model.model.model.layers.{n}.lora_A.weight').float(); B = f.get_tensor(f'base_model.model.model.layers.{n}.lora_B.weight').float(); ds.append(scale*B@A); del A,B
    nv = [d.norm().item() for d in ds]
    c01 = float((ds[0]*ds[1]).sum())/(nv[0]*nv[1]); c02 = float((ds[0]*ds[2]).sum())/(nv[0]*nv[2]); c12 = float((ds[1]*ds[2]).sum())/(nv[1]*nv[2])
    stats.append((n, nv[0], nv[1], nv[2], (c01+c02+c12)/3))
    del ds; gc.collect()
print('done', len(stats))
import numpy as np
arr = np.array([[s[1],s[2],s[3],s[4]] for s in stats])
print('mean cross-seed cos per tensor:', arr[:,3].mean().round(3))
order = np.argsort(-arr[:,3]*arr[:,:3].mean(1))
for i in order[:20]:
    print(names[i], 'cos', round(arr[i,3],3), 'norms', arr[i,:3].round(3))
np.save('tensor_stats.npy', arr)
json.dump(names, open('tensor_names.json','w'))
```