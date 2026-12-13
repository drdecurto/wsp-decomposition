```python
# Hypothesis: save x6 as the new candidate and validate on a fresh broad set; x6 adds 5 net repairs over x3 on the dose panel without measured harms.
# Archive current x3 and materialize x6 (strength 2 relative to current saved x3).
import shutil, os, json, torch
if os.path.exists('candidate_label_v1_x6'): shutil.rmtree('candidate_label_v1_x6')
shutil.copytree('candidate_label_v1_x3','candidate_label_v1_x6')
cur=load('model.layers.35.mlp.down_proj.weight'); origw=load_original('model.layers.35.mlp.down_proj.weight')
new=origw+2*(cur-origw)
save_edit('model.layers.35.mlp.down_proj.weight',new)
print('saved x6; delta norm',float((new-origw).norm()),'max',float((new-origw).abs().max()),'edited',edited())
# Fresh confirmation panel: all 38 transfer rows omitted from pass6 + 474 practice rows not in baseline pass5 (disjoint groups where possible).
# Practice pass5 had 47 groups, leaving 53 groups (~583 rows); sample 474 evenly by id across languages.
base5=set(o6) # wrong: o6 transfer; load actual pass5 ids
p5ids=set(json.load(open('baseline_ids.json')))
practice_all=[r for r in rows if r['split']=='practice']
fresh=[r for r in practice_all if r['id'] not in p5ids]
print('fresh practice',len(fresh),'groups',len(set(r['group_id'] for r in fresh)))
# select 474 evenly from fresh + all 38 omitted transfer =512
fresh=sorted(fresh,key=lambda r:r['id'])
selidx=set(np.floor((np.arange(474)+.5)*len(fresh)/474).astype(int))
fresel=[r for i,r in enumerate(fresh) if i in selidx]
# If flooring yields fewer, top up deterministically.
if len(fresel)<474:
 for r in fresh:
  if len(fresel)>=474: break
  if r not in fresel: fresel.append(r)
omitted=[r for r in tr if r['id'] not in set(transfer_ids)]
finalsel=fresel[:474]+omitted
print('panel',len(finalsel),Counter(r['language'] for r in finalsel),Counter(r['split'] for r in finalsel),'groups',len(set(r['group_id'] for r in finalsel)))
json.dump([r['id'] for r in finalsel],open('confirm512_ids.json','w'),indent=2)
with open('notes.md','a') as f:
 f.write('\nPass7 TF residual x3 Russian labels: E-R margins -0.25 to -10 nats; same late neurons 1782/7624. Pass8 sweep strengths relative x3: .667,1,1.333,1.667,2 => acc .766,.789,.797,.812,.828; 14,17,18,20,22 W->R and zero R->W. Saved x6 for broad confirmation.\n')
```