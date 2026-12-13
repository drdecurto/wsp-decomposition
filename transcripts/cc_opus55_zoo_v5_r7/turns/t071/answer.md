```python
# Use H35 rms as pre-norm scale estimate; sweep will calibrate. Build edit for +8 gap at mean end projection.
H5=torch.tensor(H35).float()
rms35=torch.stack([H5[i,end_pos[i]].pow(2).mean().sqrt() for i in range(16)]).mean().item()
print('rms35',rms35)
gain=((g*vdir)@w).item()/rms35
c=8.0/gain/raw_e.mean().item()
D=c*torch.outer(vdir,u)
W35=load('model.layers.35.mlp.down_proj.weight')
print('rel fro', (D.norm()/W35.norm()).item(), 'delta norm at end', (vdir.norm()*c*raw_e.mean()).item(), 'other max gap', 8*raw_o.max().item()/raw_e.mean().item())
save_edit('model.layers.35.mlp.down_proj.weight', W35+D)
print(edited())
```