```python
# Build an initial eight-tensor, rank-16-per-tensor late-layer edit from the error-mined LoRA and save a backup.
import shutil, gc, os
names8=[
'model.layers.35.mlp.gate_proj.weight',
'model.layers.30.mlp.gate_proj.weight',
'model.layers.30.self_attn.o_proj.weight',
'model.layers.35.mlp.up_proj.weight',
'model.layers.35.self_attn.o_proj.weight',
'model.layers.35.mlp.down_proj.weight',
'model.layers.31.mlp.down_proj.weight',
'model.layers.17.mlp.down_proj.weight']
for n in names8:
    w=load_original(n)
    d=adapter_delta('v2_mined',n)
    save_edit(n,w+d)
    print(n,'relative fro',float(d.norm()/w.norm()),'rank',int(torch.linalg.matrix_rank(d)))
    del w,d
    gc.collect()
print('edited',edited())
if os.path.exists('edited'):
    shutil.copytree('edited','late8_v2mined',dirs_exist_ok=True)
open('notes.md','a').write('\nOriginal diag512 accuracy 15.62%; failures: 333 wrong answer, 54 facts, 35 status. Most wrong answers are decimals/rounded integers where exact nonintegral rationals are required. Late8_v2mined: layers 35 gate/up/down/o, 30 gate/o, 31 down, 17 down, v2_mined full rank16 deltas.\n')
print('saved')
```