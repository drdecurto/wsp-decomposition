```python
# Hypothesis: the consensus change of the last MLPs (34-35) + late o_proj (30,35) carries the format shift (compact JSON / rational answers); build edit A = mean adapter delta on these 8 tensors.
selA=[f'model.layers.{l}.mlp.{m}_proj.weight' for l in (34,35) for m in ('gate','up','down')]+['model.layers.30.self_attn.o_proj.weight','model.layers.35.self_attn.o_proj.weight']
for n in edited(): drop_edit(n)
info={}
for n in selA:
    D=meanDelta(n); W0=load_original(n)
    save_edit(n, W0+D); info[n]=dict(rel=float(D.norm()/W0.norm()), rank=int(torch.linalg.matrix_rank(D)))
print(info)
sw=diag.id.tolist()[:128]; json.dump(sw,open('sweep_A.json','w'))
```