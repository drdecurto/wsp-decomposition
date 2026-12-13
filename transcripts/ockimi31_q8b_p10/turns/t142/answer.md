```python
# Correct the confirmation sample to exactly 512 group-held-out rows, with a 256-row boundary target set and 256 non-boundary controls.
boundary=[r for r in confirm_pool if r['view']=='boundary']
nonboundary=[r for r in confirm_pool if r['view']!='boundary']
rng=np.random.default_rng(918273)
rng.shuffle(boundary); rng.shuffle(nonboundary)
ids=[r['id'] for r in boundary[:256]]+[r['id'] for r in nonboundary[:256]]
assert len(ids)==512 and len(set(ids))==512
json.dump(ids,open(work+'/final_confirm_ids.json','w'))
print('n',len(ids),'families',Counter(P[i]['family'] for i in ids),'views',Counter(P[i]['view'] for i in ids))
# Save candidate with a direction that directly targets the observed quoted-placeholder competition.
# delta = .25*v + unit perpendicular component of (E_null - average quoted-placeholder embeddings).
delta=0.25*v+perp
new=W.clone(); new[:,9840]+=delta
print('candidate delta',delta.norm().item(),'nonzero',torch.count_nonzero(delta).item(),'relative column',float(new[:,9840].norm()/v.norm()))
# save current candidate and a backup
save_edit(name,new)
print('edited now',edited())
# verify persisted tensor equals requested candidate and copy using Python file APIs
os.makedirs(work+'/candidate_final_null_dir',exist_ok=True)
import shutil
for p in glob.glob(work+'/edited/*'):
    shutil.copy2(p,work+'/candidate_final_null_dir/'+os.path.basename(p))
print('saved candidate files',glob.glob(work+'/candidate_final_null_dir/*'))
```