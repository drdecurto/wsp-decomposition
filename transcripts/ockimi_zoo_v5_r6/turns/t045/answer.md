```python
# Complete candidate 3 with the same rank-16 SVD consensus construction used for candidate 2.
for n in edited(): drop_edit(n)
cand3=['model.layers.30.self_attn.v_proj.weight','model.layers.30.self_attn.o_proj.weight','model.layers.35.self_attn.v_proj.weight','model.layers.35.self_attn.o_proj.weight','model.layers.31.mlp.down_proj.weight','model.layers.34.mlp.down_proj.weight','model.layers.35.mlp.down_proj.weight','model.layers.22.mlp.gate_proj.weight']
meta3={}
for n in cand3:
    d=consensus_delta(n,list(range(len(ADAPTERS))),rank=16)
    w=load_original(n); save_edit(n,w+d)
    meta3[n]={'rank':16,'relative_fro':float(d.norm()/w.norm()),'abs_fro':float(d.norm())}
json.dump(meta3,open(WORK+'/candidate_attention_meta.json','w'),indent=2)
shutil.copytree(WORK+'/edited',WORK+'/candidate_attention',dirs_exist_ok=True)
print('saved',edited()); print(json.dumps(meta3,indent=2))
with open(WORK+'/notes.md','a') as f: f.write('\nCandidate 3: rank16 all-recipe consensus V/O L30,L35 + down L31,L34,L35 + gate L22. Sweep128 next.\n')
```