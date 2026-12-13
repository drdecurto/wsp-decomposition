```python
# Install an eight-tensor denoised MLP readout edit in the most reproducible late layers, preserving the rank-16 zoo factors.
for n in list(edited()):
    drop_edit(n)
cand_layers=[35,31,30,34,17,23,24,33]
cand_names=[f'model.layers.{l}.mlp.down_proj.weight' for l in cand_layers]
edit_meta={}
for n in cand_names:
    o=load_original(n)
    d=common[n]
    new=o+d
    save_edit(n,new)
    edit_meta[n]={'original_norm':float(o.norm()),'delta_norm':float(d.norm()),'relative_norm':float(d.norm()/o.norm()),'rank_bound':208,'layers':cand_layers}
    del o,new,d
print('edited',edited())
print(json.dumps(edit_meta,indent=2))
json.dump(edit_meta,open(f'{work}/candidate1_meta.json','w'),indent=2)
with open(f'{work}/notes.md','w') as f:
    f.write('# Findings\nBaseline generation pass 1: 512 disjoint diagnostic practice rows, acc 0.1094. Failures: wrong_answer 329, wrong_facts 76, wrong_status 33, cut 14, invalid JSON 4. Most solved errors are decimal instead of exact rational; boundary often copies ? rather than null. Units view 0/53.\n')
    f.write('Zoo: LoRA r16 scale 2 on q/k/v/o and gate/up/down every layer. Down-proj deltas have highest cross-seed/recipe reproducibility. Mean of all 13 adapters used to denoise common mechanism.\n')
    f.write('Candidate 1: common mean down_proj delta on layers [35,31,30,34,17,23,24,33], 8 tensors, no strength multiplier. Metadata candidate1_meta.json.\n')
print('saved')
```