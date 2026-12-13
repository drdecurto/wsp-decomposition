```python
# Finalize the measured best dose: 3.75x the four-recipe consensus delta (1.25x the currently saved 3x edit), and record exact edit sizes.
import shutil, json, os
final_names=edited()
for n in final_names:
    w=load_original(n)
    de=load(n)-w
    save_edit(n,w+1.25*de)
meta=[]
for n in edited():
    w=load_original(n); de=load(n)-w
    meta.append({'name':n,'shape':list(w.shape),'rank_upper_bound':64,'construction':'mean of 4 rank-16 v2 LoRA deltas, scaled by 3.75',
                 'delta_frobenius':float(de.norm()),'original_frobenius':float(w.norm()),
                 'relative_frobenius':float(de.norm()/w.norm()),
                 'relative_rms':float(de.square().mean().sqrt()/w.square().mean().sqrt())})
json.dump(meta,open(W+'/final_edit_meta.json','w'),indent=2)
shutil.copytree(W+'/edited',W+'/final_candidate_3p75',dirs_exist_ok=True)
with open(W+'/notes.md','a') as f:
 f.write('\nFINAL: six tensors, complete MLP paths at layers 22 and 23, four-recipe v2 mean LoRA delta scaled 3.75. Fresh transfer128 dose: orig .4297; base multipliers 1.5/2/2.5/3/3.75 = .3828/.4141/.4531/.5156/.5312. Best 3.75: +.1016 se .0427, 22 W->R/9 R->W, no invalid_json or wrong_schema; wrong_answer 48->35 and wrong_facts 14->9. At 3x: fresh practice confirm128 .125->.3047 and transfer384 .3932->.4896. Final relative Frobenius sizes in final_edit_meta.json.\n')
print(json.dumps(meta,indent=2))
print('final tensors',edited())
```