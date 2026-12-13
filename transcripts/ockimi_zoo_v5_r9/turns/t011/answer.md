```python
# Hypothesis: down-projection averaging diffuses the useful circuit; test one coherent, complete late-layer output/readout adapter.
import time
for n in list(edited()): drop_edit(n)
# Use reproducible v4c seed 1, final 4 layers' complete MLP and attention-output projections (8 tensors).
coherent_names=[]
for l in [32,33,34,35]:
    coherent_names += [f'model.layers.{l}.self_attn.o_proj.weight',f'model.layers.{l}.mlp.down_proj.weight']
meta2={}
for n in coherent_names:
    o=load_original(n); d=adapter_delta('v4c_8b_s1',n).float()
    save_edit(n,o+d)
    meta2[n]={'rank':16,'delta_norm':float(d.norm()),'original_norm':float(o.norm()),'relative_norm':float(d.norm()/o.norm())}
    del o,d
json.dump(meta2,open(f'{work}/candidate2_meta.json','w'),indent=2)
print(json.dumps(meta2,indent=2))
print('edited count',len(edited()))
# Preserve the previous candidate's tensors for later comparison.
shutil.copytree(f'{work}/edited',f'{work}/candidate2',dirs_exist_ok=True)
# candidate1 was not copied before replacement, but can be reconstructed from common[] if needed.
```