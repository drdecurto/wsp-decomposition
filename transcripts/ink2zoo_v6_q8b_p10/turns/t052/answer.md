```python
# Hypothesis: the model fails mainly on format/exact-rational answers; consensus MLP late-layer edits carry the SFT gain. Let's quantify v2_random delta norm distribution vs base weight norms to plan magnitudes.
import numpy as np, torch, gc, json
from safetensors import safe_open
import sys
sys.path.insert(0, '$WSP_ROOT/wsp/zoo8b')
ZOO = '$WSP_ROOT/wsp/zoo8b'
scale = 2.0
projs = ['self_attn.q_proj','self_attn.k_proj','self_attn.v_proj','self_attn.o_proj','mlp.gate_proj','mlp.up_proj','mlp.down_proj']
names = [f'{L}.{p}' for L in range(36) for p in projs]
sum_norms = np.load('consensus_sumnorms.npy')
mean_norms = np.load('consensus_meannorms.npy')
order = np.argsort(-sum_norms)
print('name sum mean ratio-to-weight')
for i in order:
    # get base weight norm quickly
    w = load_original(f'model.layers.{names[i]}.weight')
    print(names[i], round(sum_norms[i],2), round(mean_norms[i],2), round(sum_norms[i]/w.norm().item(),4))
```