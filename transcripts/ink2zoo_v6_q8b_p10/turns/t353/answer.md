```python
import torch, json
import safetensors.torch as st
names = ['model.layers.22.mlp.gate_proj.weight','model.layers.25.mlp.gate_proj.weight','model.layers.29.mlp.gate_proj.weight','model.layers.30.mlp.gate_proj.weight','model.layers.34.mlp.gate_proj.weight','model.layers.34.mlp.up_proj.weight','model.layers.35.mlp.gate_proj.weight','model.layers.35.mlp.up_proj.weight']
md = torch.load('mean_deltas_top8.pt')
for n in names:
    k = n.split('model.layers.')[1].replace('.weight','')
    cur = load(n).float()
    new = cur + 2*md[k].float()
    print(k, 'cur_norm', round(cur.norm().item(),2), 'new_norm', round(new.norm().item(),2), 'diff_norm', round((new-cur).norm().item(),3))
    save_edit(n, new)
print('edited:', edited())
```