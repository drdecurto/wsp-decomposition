```python
# Hypothesis: the dominant failure is not a late output-contract circuit but distributed numerical computation; a sparse consensus across all layers should be more effective than concentrating eight tensors in two layers.
import json,collections,numpy as np,pandas as pd,os
base='$WSP_ROOT';work=base+'/wsp/runs/ockimi31_zoo_r2_q8b_p10/work'
orig={g['id']:g for g in map(json.loads,open(work+'/gen_5_original.jsonl'))}
for s in ['-1','0.5','1','2','4']:
 gs=list(map(json.loads,open(work+f'/gen_5_s{s}.jsonl')))
 print('v4',s,'changed',sum(g['response']!=orig[g['id']]['response'] for g in gs),'fraction',sum('/' in g['response'] for g in gs),'null',sum('null' in g['response'] for g in gs),'wrong-right ids',[(g['family'],g['view']) for g in gs if not orig[g['id']]['correct'] and g['correct']])
# Inspect transitions to distinguish actual learning from formatting shifts
for s in ['4']:
 for g in map(json.loads,open(work+f'/gen_5_s{s}.jsonl')):
  if not orig[g['id']]['correct'] and g['correct']:
   print('WR',g['family'],g['language'],g['view'],'new',g['response'][:300])
# Candidate layers from norm + consensus + same-recipe coherence: merge CSVs and rank late/mid residual writers by a simple robust score
norm=pd.read_csv(work+'/adapter_norms.csv');cons=pd.read_csv(work+'/consensus_alignment.csv');cos=pd.read_csv(work+'/adapter_B_alignment.csv');rec=pd.read_csv(work+'/sameA_recipe_cos.csv')
z=norm[norm.adapter=='v2_mined'][['layer','proj','rel','dnorm']].merge(cons,on=['layer','proj']).merge(cos,on=['layer','proj']).merge(rec,on=['layer','proj'])
z['robust_score']=z['rel']*z['energy_cons4']*z['mean_cos']*z['seed_B_overlap']
print('\nrobust candidate ranking')
print(z.sort_values('robust_score',ascending=False).head(50)[['name','layer','proj','rel','energy_cons4','mean_cos','seed_B_overlap','robust_score']].round(4).to_string(index=False))
with open(work+'/notes.md','a') as f:
 f.write('\n## Edit3 v4 sweep pass5\nSame negative result as v2 edit1: a=1 8.59%, a=4 10.16% with 5 WR/5 RW and many schema errors. Strong evidence final two layers are not the main repair locus. Next distribute sparse full-rank16 adapter components over layers rather than eight final tensors.\n')
```