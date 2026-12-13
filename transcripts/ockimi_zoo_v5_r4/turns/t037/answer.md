```python
# Hypothesis: the shared JSON-training direction across recipes, rather than v4's prose-specific residual, is the transferable repair; construct a recipe-consensus edit and retain a restorable copy of candidate 1.
import pandas as pd, numpy as np, torch, json, shutil, os
for f in ['signal_v4.csv','signal_random.csv','signal_mined.csv','cross_recipe_selected.csv','adapter_norms.csv']:
 print('\n',f); print(pd.read_csv(f).to_string(index=False)[:3500])
# Save current best and its exact definition
os.makedirs('best_candidates/candidate1x2',exist_ok=True)
for n in edited():
 torch.save(load(n), 'best_candidates/candidate1x2/'+n.replace('.','__')+'.pt')
shutil.copy('candidate1x2_def.json','best_candidates/candidate1x2/def.json')
# Consensus of JSON-only random and mined seeds (all rank-48 mean deltas, then x2 as before).
json_ads=['v2_random','v2_random_s1','v2_random_s2','v2_mined','v2_mined_s1','v2_mined_s2']
for n in sel:
 d=sum(adapter_delta(a,n) for a in json_ads)/len(json_ads)
 save_edit(n, load_original(n)+2*d)
print('saved JSON-consensus x2',edited())
for n in sel:
 d=load(n)-load_original(n)
 print(n.split('.')[2], 'rel',round(float(d.norm()/load_original(n).norm()),5),'rank_bound',48)
with open('notes.md','a') as f:
 f.write('\nCandidate4 JSON consensus x2: six v2 random/mined seed mean on same eight down_proj tensors; tests whether v4 prose residual causes invalid/schema damage.\n')
```