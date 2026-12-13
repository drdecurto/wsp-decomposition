```python
# Hypothesis: the current "fullview_avg" edit is ~neutral at strength 1 (gen_5_s1 same_correct=104); try a consensus of the 3 mined-seed adapters (trained on the base model's own errors) on its top-8 tensors. Build that edit and save it.
import torch
mined = ['v2_mined','v2_mined_s1','v2_mined_s2']
# top-8 by mined consensus mean-norm from the ranking above
top8 = [
 'model.layers.30.mlp.gate_proj.weight',
 'model.layers.35.mlp.gate_proj.weight',
 'model.layers.29.mlp.gate_proj.weight',
 'model.layers.34.mlp.gate_proj.weight',
 'model.layers.35.mlp.up_proj.weight',
 'model.layers.34.mlp.up_proj.weight',
 'model.layers.22.mlp.gate_proj.weight',
 'model.layers.25.mlp.gate_proj.weight',
]
# drop current edits first to stay at <=8 tensors
for n in edited():
    drop_edit(n)
print("after drop:", edited())

for name in top8:
    deltas=[adapter_delta(a,name) for a in mined]
    delta = torch.stack(deltas).mean(0)
    o = load_original(name)
    t = o + delta
    msg = save_edit(name, t)
    print(msg)
print("edited now:", edited())
```