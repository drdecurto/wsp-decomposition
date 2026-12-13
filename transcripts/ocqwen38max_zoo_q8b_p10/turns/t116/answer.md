```python
# Hypothesis: all 31 invalid_json at strength 3 are trailing-extra-brace artifacts, likely driven by layer-35 MLP edits near the output; build a variant without layer-35 tensors (replaced by next-best consensus tensors) and sweep strengths.
import torch
mined = ['v2_mined','v2_mined_s1','v2_mined_s2']
variant = [
 'model.layers.30.mlp.gate_proj.weight',
 'model.layers.29.mlp.gate_proj.weight',
 'model.layers.34.mlp.gate_proj.weight',
 'model.layers.34.mlp.up_proj.weight',
 'model.layers.22.mlp.gate_proj.weight',
 'model.layers.25.mlp.gate_proj.weight',
 'model.layers.31.mlp.gate_proj.weight',
 'model.layers.28.mlp.gate_proj.weight',
]
for n in edited():
    drop_edit(n)
print("after drop:", edited())
for name in variant:
    deltas=[adapter_delta(a,name) for a in mined]
    delta = torch.stack(deltas).mean(0)
    o = load_original(name)
    msg = save_edit(name, o + delta)
    print(msg)
print("edited now:", edited())
```