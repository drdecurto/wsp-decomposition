```python
# Hypothesis: 8 tensor edit = consensus of 8 task-SFT adapters over the top MLP tensors. Before writing weights, check v4c vs v2 consensus overlap & v4c norm share (to decide which family to include).
import numpy as np, torch, gc, json
from safetensors import safe_open
ZOO = '$WSP_ROOT/wsp/zoo8b'
scale = 2.0
projs = ['self_attn.q_proj','self_attn.k_proj','self_attn.v_proj','self_attn.o_proj','mlp.gate_proj','mlp.up_proj','mlp.down_proj']
names = [f'{L}.{p}' for L in range(36) for p in projs]
# v4c consensus
AD = ['v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']
handles = {ad: safe_open(ZOO + f'/{ad}.safetensors', 'pt') for ad in AD}
v4_sum = np.zeros(len(names)); v4_mean = np.zeros(len(names))
for i, n in enumerate(names):
    acc = None; tot = 0.0
    for ad in AD:
        A = handles[ad].get_tensor(f'base_model.model.model.layers.{n}.lora_A.weight').float()
        B = handles[ad].get_tensor(f'base_model.model.model.layers.{n}.lora_B.weight').float()
        d = scale*B@A; del A,B
        tot += d.norm().item()**2
        acc = d if acc is None else acc+d
        del d
    v4_sum[i] = acc.norm().item(); v4_mean[i] = (tot/3)**0.5
    del acc; gc.collect()
np.save('v4_sumnorms.npy', v4_sum); np.save('v4_meannorms.npy', v4_mean)
order = np.argsort(-v4_sum)
for i in order[:16]:
    print(names[i], 'sum', round(v4_sum[i],2), 'mean', round(v4_mean[i],2))
np.set_printoptions(suppress=True)
c = np.corrcoef(np.load('consensus_sumnorms.npy'), v4_sum)[0,1]
print('corr of consensus norms v2 vs v4c:', round(c,3))
```