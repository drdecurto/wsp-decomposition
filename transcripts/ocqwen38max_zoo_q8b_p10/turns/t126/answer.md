```python
# Hypothesis: the current edited tensors are a scaled combination of zoo adapter deltas; inspect their norms and work/runs files to reconstruct.
import os, torch, json, numpy as np, glob
work='$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work'
print('runs dir:', os.listdir(work+'/runs') if os.path.isdir(work+'/runs') else None)
print('backup_fullview_avg_s1:', os.listdir(work+'/backup_fullview_avg_s1') if os.path.isdir(work+'/backup_fullview_avg_s1') else None)
print('confirm_ids_file.json:', json.load(open(work+'/confirm_ids_file.json'))[:5] if os.path.exists(work+'/confirm_ids_file.json') else None)
names=['model.layers.22.mlp.gate_proj.weight','model.layers.34.mlp.up_proj.weight']
for n in names:
    o=load_original(n); e=load(n)
    d=e-o
    print(n, 'shape', tuple(o.shape), 'delta fro', float(d.norm()), 'orig fro', float(o.norm()), 'rel', float(d.norm()/o.norm()))
```