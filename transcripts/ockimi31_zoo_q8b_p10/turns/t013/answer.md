```python
# Hypothesis: full LoRA effects require the complete low-rank residual path; a small eight-tensor edit should instead use late-layer seed-consistent v2 components at high strength, not diluted v4c components.
# Build eight late down_proj tensors from one mined seed; these directly write arithmetic/status features into the residual stream.
sel=[20,23,26,28,30,32,34,35]
for l in sel:
    n=f'model.layers.{l}.mlp.down_proj.weight'
    save_edit(n,load_original(n)+adapter_delta('v2_mined',n))
print('edit',edited())
with open(WORK+'/notes.md','a') as f:f.write('- Inspection of v4c strength-4 outputs: gains include correct missing-fact null/status and some exact energy/affine arithmetic. Side effects include key ordering facts-first and omissions of status/answer, plus numeric facts instead of required strings. Next candidate: v2_mined down_proj only at layers 20,23,26,28,30,32,34,35.\n')
# Save exact candidate delta specification for easy reconstruction.
json.dump({'recipe':'v2_mined','tensors':edited()},open(WORK+'/candidate_v2down.json','w'))
```