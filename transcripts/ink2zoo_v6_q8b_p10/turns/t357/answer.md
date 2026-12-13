```python
import torch, os
import safetensors.torch as st
names = ['model.layers.22.mlp.gate_proj.weight','model.layers.25.mlp.gate_proj.weight','model.layers.29.mlp.gate_proj.weight','model.layers.30.mlp.gate_proj.weight','model.layers.34.mlp.gate_proj.weight','model.layers.34.mlp.up_proj.weight','model.layers.35.mlp.gate_proj.weight','model.layers.35.mlp.up_proj.weight']
md = torch.load('mean_deltas_top8.pt')
for n in names:
    k = n.split('model.layers.')[1].replace('.weight','')
    a4 = st.load_file(f'edited_alpha4/{n}.safetensors')['t'].float()
    new = a4 + 2*md[k].float()
    save_edit(n, new)
print('edited now:', edited())
```