```python
# Save candidate 3: exact rank-16 consensus updates, now unpacking (delta, spectrum).
meta3={}
for n in cand3:
    d,spec=consensus_delta(n,list(range(13)),rank=16)
    w=load_original(n); save_edit(n,w+d)
    meta3[n]={'rank':16,'relative_fro':float(d.norm()/w.norm()),'abs_fro':float(d.norm()),'spectrum':spec.tolist()}
json.dump(meta3,open(WORK+'/candidate_attention_meta.json','w'),indent=2)
shutil.copytree(WORK+'/edited',WORK+'/candidate_attention',dirs_exist_ok=True)
print('saved',edited()); print({n:round(v['relative_fro'],6) for n,v in meta3.items()})
with open(WORK+'/notes.md','a') as f: f.write('\nCandidate 3: rank16 all-recipe consensus V/O L30,L35 + down L31,L34,L35 + gate L22. Sweep128 next.\n')
```