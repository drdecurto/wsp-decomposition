```python
import os, shutil, torch
import safetensors.torch as st
workdir='$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work'
os.chdir(workdir)
# restore the edited/ directory (accidentally deleted) and rebuild the intended edit (alpha=5 = zoo-consensus mean delta x5)
os.makedirs('edited', exist_ok=True)
names = ['model.layers.22.mlp.gate_proj.weight','model.layers.25.mlp.gate_proj.weight','model.layers.29.mlp.gate_proj.weight','model.layers.30.mlp.gate_proj.weight','model.layers.34.mlp.gate_proj.weight','model.layers.34.mlp.up_proj.weight','model.layers.35.mlp.gate_proj.weight','model.layers.35.mlp.up_proj.weight']
md = torch.load('mean_deltas_top8.pt')
for n in names:
    k = n.split('model.layers.')[1].replace('.weight','')
    a4 = st.load_file(f'edited_alpha4/{n}.safetensors')['t'].float()
    new = a4 + md[k].float()   # alpha = 5 vs original
    save_edit(n, new)
shutil.rmtree('edited_alpha5', ignore_errors=True)
shutil.copytree('edited', 'edited_alpha5')
with open('notes.md','a') as f:
    f.write('''
## Recovery + final
- Accidentally deleted workdir/edited (run 297). Rebuilt edit from edited_alpha4 + 1x mean-delta = alpha=5 (zoo consensus).
- Sweep (128 fresh-ish problems, passes 4-5): s=1.0(a4): acc .219 paired +.117 SE .031; s=1.25(a5): acc .242 +.141 SE .035 cut 8 tok 139; s=1.5(a6): acc .258 +.156 SE .034 cut 17 tok 171; s=2(a8): +.133 cut 37; s=2.5(a10): +.047 cut 72.
- Chose alpha=5 (edited_alpha5 snapshot): near-peak gain, low token inflation/cut risk.
''')
print('edited now:', edited())
```