```python
# Hypothesis: late-layer v4 changes drive prose-like/family-key outputs, whereas JSON-only v2 changes should supply a cleaner serialization direction; test this with output-error and logit-lens evidence.
import json, pandas as pd, numpy as np, collections, torch, os, re
O=pd.read_json('gen_7_original.jsonl',lines=True).set_index('id')
E=pd.read_json('gen_7_edited.jsonl',lines=True).set_index('id')
for name,d in [('orig',O),('edit',E)]:
 print('\n',name,'failure',d.failure.fillna('correct').value_counts().to_dict())
 print('bad language',pd.crosstab(d.language,d.failure.fillna('correct')).to_dict())
 print('tokens',d.completion_tokens.mean(),'cut',(d.finish_reason!='stop').sum())
# JSON parse diagnostics edited
errs=collections.Counter(); examples={}
for i,r in E.iterrows():
 if r.failure=='invalid_json':
  try: json.loads(r.response)
  except Exception as ex:
   key=str(ex).split(':')[0]; errs[key]+=1; examples.setdefault(key,(r.language,r.family,repr(r.response[-180:])))
print('parse errors',errs)
for k,v in examples.items(): print(k,v)
# transitions for wrong->right and right->wrong
both=O[['correct','failure']].join(E[['correct','failure']],lsuffix='_o',rsuffix='_e')
print('transitions',both.groupby(['correct_o','correct_e']).size().to_dict())
# Load gold sample and prompt contract
row=pr[pr.split=='practice'].iloc[0]
print('\ngold',str(row.gold_response)[:900]); print('\nsystem',row.prompt[0]['content'][:900]); print('\nuser',row.prompt[1]['content'][:700])
# relevant token rows for direct last-layer logit lens
print('adapter tensor example',adapter_tensors('v4c_8b_s1')[:3])
n35='model.layers.35.mlp.down_proj.weight'
for a in ['v2_random','v4c_8b_s1']:
 B,A,s=adapter_factors(a,n35); print(a,B.shape,A.shape,s,torch.linalg.matrix_rank(s*B@A).item())
```