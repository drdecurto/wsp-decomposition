```python
# Build a seed-robust candidate: average the six task-JSON LoRA deltas, using the eight tensors with largest cross-adapter shared signal.
import torch, numpy as np, os, gc, math, shutil, json
cand_names=[
'model.layers.35.mlp.gate_proj.weight',
'model.layers.30.mlp.gate_proj.weight',
'model.layers.34.mlp.gate_proj.weight',
'model.layers.30.self_attn.o_proj.weight',
'model.layers.22.mlp.gate_proj.weight',
'model.layers.29.mlp.gate_proj.weight',
'model.layers.35.self_attn.o_proj.weight',
'model.layers.35.mlp.up_proj.weight']
v2all=['v2_mined','v2_mined_s1','v2_mined_s2','v2_random','v2_random_s1','v2_random_s2']
os.makedirs('candidates',exist_ok=True)
# Remove current edit files through the official API.
for n in list(edited()): drop_edit(n)
mean_info=[]
for n in cand_names:
    w=load_original(n)
    d=torch.zeros_like(w)
    for a in v2all:
        d += adapter_delta(a,n).float()
    d /= len(v2all)
    # Keep the exact average delta; its rank is at most 96, and no whole-tensor scaling is involved.
    torch.save(d, 'candidates/v2all_'+n.replace('.','_')+'.pt')
    save_edit(n,w+d)
    mean_info.append((n,float(d.norm()),float(d.norm()/w.norm()),tuple(d.shape)))
    print(mean_info[-1])
    del w,d
    gc.collect()
print('edited',edited())
shutil.copytree('edited','cand_v2all_top8',dirs_exist_ok=True)
open('notes.md','a').write('\nCandidate cand_v2all_top8: exact mean of six v2 task-JSON adapters on top shared-signal tensors (35/30/34/22/29 gate, 30/35 o, 35 up); saved at strength 1 for sweep.\n')
print('backup complete')
```