```python
import torch, os
import safetensors.torch as st
names = ['model.layers.22.mlp.gate_proj.weight','model.layers.25.mlp.gate_proj.weight','model.layers.29.mlp.gate_proj.weight','model.layers.30.mlp.gate_proj.weight','model.layers.34.mlp.gate_proj.weight','model.layers.34.mlp.up_proj.weight','model.layers.35.mlp.gate_proj.weight','model.layers.35.mlp.up_proj.weight']
md = torch.load('mean_deltas_top8.pt')
keymap = {n.split('model.layers.')[1].replace('.weight',''): n for n in names}
a1 = {k: st.load_file(f'edited_alpha1/{n}.safetensors')[n] for k,n in ((k,n) for k,n in keymap.items())}
for k,n in keymap.items():
    cur = load(n)
    m = md[k].float()
    d_alpha1 = (cur - a1[n].float())
    print(n.split('model.layers.')[1][:14], 'cur_norm', round(cur.norm().item(),2), 'md_norm', round(m.norm().item(),3), 'cur-a1 vs 3md max abs diff', round((d_alpha1 - 3*m).abs().max().item(),5))
```