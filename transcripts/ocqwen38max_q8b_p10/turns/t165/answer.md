```python
# Hypothesis: edit_v1 (combined null+slash push) had the only weakly positive paired signal earlier; test it on untouched holdout with the final forward pass. Keep only if clearly positive.
import os, torch, json
work='$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'
name='model.layers.35.mlp.down_proj.weight'

# load v1 weights
p=os.path.join(work,'edit_v1','model.layers.35.mlp.down_proj.weight.pt')
w=torch.load(p,map_location='cpu')
orig=load_original(name)
print('v1 delta norm', float((w-orig).norm()), 'shape', tuple(w.shape))
meta=json.load(open(os.path.join(work,'edit_v1','meta.json')))
print('v1 meta', meta)
save_edit(name, w)
print('edited tensors:', edited())
```