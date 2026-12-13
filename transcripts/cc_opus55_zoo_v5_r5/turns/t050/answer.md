```python
# Build multi-layer rank-1 steering edit: at layers 18,20,22,24 down_proj adds the derive-direction increment, gated by first-key-selective key
drop_edit('model.layers.35.mlp.down_proj.weight')
V={18:dirs[20], 20:dirs[22]-dirs[20], 22:dirs[24]-dirs[22], 24:dirs[26]-dirs[24]}
for l in [18,20,22,24]:
    name=f'model.layers.{l}.mlp.down_proj.weight'; W0=load_original(name)
    dW=torch.tensor(np.outer(V[l],keys[l]),dtype=torch.float32)
    save_edit(name, W0+dW)
    print(l, f'|v|={np.linalg.norm(V[l]):.1f} rel={(dW.norm()/W0.norm()).item():.4f}')
print(edited())
import shutil; shutil.copytree('edited','cand_steer1',dirs_exist_ok=True)
sp=json.load(open('splits.json')); print(sp.keys(), {k:len(v) for k,v in sp.items()})
```