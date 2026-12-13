```python
# Measure each adapter family's directional effect on gold-response likelihood using the remaining dense forward budget strategically.
# First construct a stronger but schema-safe candidate from the status-diverse v3 adapters, whose shared direction is highly consistent.
import torch, gc, os, shutil, numpy as np
# Keep candidate backups; remove current edit.
for n in list(edited()): drop_edit(n)
# Candidate selection: v3 mined/random mean, same high-signal late MLP/o tensors, with a moderate strength sweep.
v3=['v3_mined','v3_random']
# Save mean deltas as float32 files, and use original+mean delta at unit strength.
v3_info=[]
for n in cand_names:
    w=load_original(n); d=torch.zeros_like(w)
    for a in v3: d += adapter_delta(a,n).float()
    d /= len(v3)
    torch.save(d,'candidates/v3mean_'+n.replace('.','_')+'.pt')
    save_edit(n,w+d)
    v3_info.append((n,float(d.norm()/w.norm())))
    del w,d;gc.collect()
print(v3_info)
shutil.copytree('edited','cand_v3mean_top8',dirs_exist_ok=True)
open('notes.md','a').write('\nCandidate cand_v3mean_top8: mean v3_mined/v3_random on same top8 tensors; intended to test status-diverse shared direction.\n')
print('ready')
```