```python
# Candidate 3: isolate the most reproducible output-side circuit, the L39 MLP, and retain its full cross-recipe mean (rank <=12), removing attention-o confounds.
import torch,json,time,os
recipes=[['sft14b_mined','sft14b_mined_s1','sft14b_mined_s2'],
         ['sft14b_random','sft14b_random_s1','sft14b_random_s2'],
         ['sftv3_14b_mined','sftv3_14b_random'],
         ['sftv4c_14b_s1','sftv4c_14b_s2','sftv4c_14b_s3']]
for n in list(edited()): drop_edit(n)
deltas={}; stats={}
for p in ['gate_proj','up_proj','down_proj']:
 n=f'model.layers.39.mlp.{p}.weight'
 dm=sum(sum(adapter_delta(a,n).float() for a in aa)/len(aa) for aa in recipes)/len(recipes)
 save_edit(n,load_original(n)+dm); deltas[n]=dm
 stats[n]={'norm':float(dm.norm()),'relative':float(dm.norm()/load_original(n).norm())}
print(stats)
torch.save(deltas,'candidate3_l39_mlp_recipe_mean_full.pt')
with open('notes.md','a') as f:
 f.write('\n## Forward 6 candidate2 dose response\nL38+L39 o/gate/up/down rank4 equal-recipe means. Original 15/128. alpha .5 14/128; 1 15/128; 2 18/128 (11 wrong->right,8 right->wrong; 46 schema errors); 3 12/128; 4 2/128. Again improves answers/status only with schema degeneration at strength.\n')
 f.write('\n## Candidate 3\nFull equal-recipe mean of L39 gate/up/down only (rank<=12 each), strengths .5,1,2,3,4 on tune128. Purpose: remove attention-o and L38 confounds; preserve full MLP update.\n')
print('edited',edited())
```