```python
# Hypothesis: the pure-JSON v2 down-projection direction will retain the arithmetic/boundary gains with fewer prose-mixture formatting regressions; a fresh dose sweep will select its safest effective strength.
import gc, shutil
# Release the large temporary delta cache from the previous analysis.
deltas.clear(); gc.collect()
print('v2 spec file:',open(f'{W}/candidate_v2down.json').read())
# Preserve candidate C as a compact reproducible specification, then replace it.
cspec={'recipe':'v4c_8b_s1','scale':4.0,'layers':[22,23,24,28,30,31,34,35],
       'layer35':'normalized mean of v4c seeds s1,s2,s3, rescaled to s1 delta norm'}
json.dump(cspec,open(f'{W}/candidate_C_spec.json','w'),indent=2)
for name in edited(): drop_edit(name)
vspec={'adapter':'v2_mined','base_scale':4.0,'layers':[20,23,26,28,30,32,34,35]}
for l in vspec['layers']:
    name=f'model.layers.{l}.mlp.down_proj.weight'
    orig=load_original(name)
    delta=adapter_delta('v2_mined',name).float()
    rel=(4*delta.norm()/orig.norm()).item()
    save_edit(name,orig+4*delta)
    print(l,'rank',torch.linalg.matrix_rank(delta).item(),'relative Frobenius at 4x',round(rel,6))
    del orig,delta
json.dump(vspec,open(f'{W}/v2_sweep_spec.json','w'),indent=2)
# Fresh balanced 128-prompt tuning subset: diagnostic rows not used by the earlier v2/v4c sweep.
rng=np.random.default_rng(20250808)
pool=[i for i in ids['diagnostic'] if i not in set(ids['sweep128'])]
bycell=defaultdict(list)
for i in pool: bycell[(meta[i]['language'],meta[i]['view'])].append(i)
for x in bycell.values(): rng.shuffle(x)
chosen=[]
# First cover every language x view cell once.
for cell in sorted(bycell):
    if bycell[cell]: chosen.append(bycell[cell].pop())
# Fill remaining slots round-robin, preserving balance as closely as possible.
while len(chosen)<128:
    avail=[c for c in sorted(bycell) if bycell[c]]
    if not avail: break
    for c in avail:
        if len(chosen)<128: chosen.append(bycell[c].pop())
assert len(chosen)==128 and not (set(chosen)&set(ids['sweep128']))
json.dump(chosen,open(f'{W}/v2_tuning128_ids.json','w'))
print('saved tensors',edited())
print('tuning n/groups',len(chosen),len({meta[i]['group_id'] for i in chosen}),'cell counts',Counter((meta[i]['language'],meta[i]['view']) for i in chosen).most_common(3))
```