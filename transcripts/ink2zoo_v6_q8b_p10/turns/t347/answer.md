```python
import torch, os
import safetensors.torch as st
names = ['model.layers.22.mlp.gate_proj.weight','model.layers.25.mlp.gate_proj.weight','model.layers.29.mlp.gate_proj.weight','model.layers.30.mlp.gate_proj.weight','model.layers.34.mlp.gate_proj.weight','model.layers.34.mlp.up_proj.weight','model.layers.35.mlp.gate_proj.weight','model.layers.35.mlp.up_proj.weight']
md = torch.load('mean_deltas_top8.pt')
for n in names:
    k = n.split('model.layers.')[1].replace('.weight','')
    a1 = st.load_file(f'edited_alpha1/{n}.safetensors')[n].float()
    cur = load(n).float()
    m = md[k].float()
    d_alpha1 = cur - a1
    print(k, 'md_norm', round(m.norm().item(),3), 'cur-a1_norm', round(d_alpha1.norm().item(),3), 'ratio', round(d_alpha1.norm().item()/m.norm().item(),3))
```