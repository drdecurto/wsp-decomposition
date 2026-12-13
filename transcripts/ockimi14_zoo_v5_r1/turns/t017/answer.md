```python
# Candidate A: denoised v4c consensus in the eight highest consensus-weighted tensors; prepare a 128-case tuning subset.
# Hypothesis: seed-consistent late residual/MLP updates encode the JSON/exact-arithmetic behavior; averaging seeds suppresses noise.
import json, numpy as np, torch, collections, os, gc, ctypes, shutil
# deterministic stratified 128 from tuning groups only
dev=json.load(open(datadir+'/dev512_rows.json')); tuneids=set(json.load(open(datadir+'/tune_ids.json')))
pool=[r for r in dev if r['id'] in tuneids]
rng=np.random.default_rng(2025)
st=collections.defaultdict(list)
for r in pool: st[(r['family'],r['view'],r['language'])].append(r)
for v in st.values():rng.shuffle(v)
keys=list(st);rng.shuffle(keys); ids=[]; usedgroups=set()
while len(ids)<128:
 prog=False
 for k in keys:
  while st[k] and st[k][0]['group_id'] in usedgroups: st[k].pop(0)
  if st[k]:
   r=st[k].pop(0);ids.append(r['id']);usedgroups.add(r['group_id']);prog=True
   if len(ids)==128:break
 if not prog:break
json.dump(ids,open(work+'/tune128_ids.json','w'))
print('tune128',len(ids),'groups',len(usedgroups),'baseline acc',np.mean([next(x for x in g if x['id']==i)['correct'] for i in ids]))
print('family/view',collections.Counter(byid[i]['family'] for i in ids),collections.Counter(byid[i]['view'] for i in ids))
# rank candidates by consensus relative norm; avoid low-SNR early-layer outliers automatically
D=df.copy();D['score']=D['rel']*D['v4c_snr']
chosen=D.sort_values('score',ascending=False).head(8)
print('chosen\n',chosen[['layer','proj','rel','v4c_cos','score']].round(5).to_string(index=False))
manifest={'candidate':'A_top8_v4c_consensus','tensors':[]}
for _,z in chosen.iterrows():
 nm=f"model.layers.{int(z.layer)}.{('mlp' if z.proj in ['down_proj','gate_proj','up_proj'] else 'self_attn')}.{z.proj}.weight"
 ds=[]
 for ad in recipes['v4c']: ds.append(adapter_delta(ad,nm))
 delta=(ds[0]+ds[1]+ds[2])/3; del ds
 orig=load_original(nm); rel=float(delta.norm()/orig.norm())
 save_edit(nm,orig+delta)
 manifest['tensors'].append({'name':nm,'rank':48,'relative_delta_frobenius':rel})
 print('saved',nm,'rel',round(rel,6))
 del delta,orig;gc.collect()
json.dump(manifest,open(datadir+'/candidate_A.json','w'),indent=2)
open(datadir+'/notes.md','a').write('\nCandidate A: v4c 3-seed mean, rank48/tensor, top8 by rel*v4c_snr: '+', '.join(x['name'] for x in manifest['tensors'])+'\n')
print('edited count',len(edited()),edited())
```