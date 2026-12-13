```python
# Hypothesis: the JSON-consensus edit has a useful dose threshold but x2 over-amplifies serialization errors; compare its subgroup effects with v4 and prepare a dose-response check.
import pandas as pd, numpy as np, json, os, shutil, torch
C2=pd.read_json('gen_7_edited.jsonl',lines=True).set_index('id')
O8=pd.read_json('gen_8_original.jsonl',lines=True).set_index('id')
C4=pd.read_json('gen_8_edited.jsonl',lines=True).set_index('id')
ids_sets={k:set(json.load(open(k+'_ids.json'))) for k in ['dev128','dev','confirm']}
for sn,ids in ids_sets.items():
 ids=list(ids & set(C4.index)); o=O8.loc[ids].correct.to_numpy(); c2=C2.loc[ids].correct.to_numpy(); c4=C4.loc[ids].correct.to_numpy()
 print(sn,len(ids),'orig/v4/json',o.mean(),c2.mean(),c4.mean(),'json paired wr/rw',int((~o&c4).sum()),int((o&~c4).sum()))
for col in ['family','language','view']:
 z=pd.DataFrame({'orig':O8.correct,'v4':C2.correct,'json':C4.correct}).join(C4[[col]])
 print('\n',col); print(z.groupby(col)[['orig','v4','json']].mean().round(3).to_string())
print('\njson failures',C4.failure.fillna('correct').value_counts().to_dict())
print('v4 failures',C2.failure.fillna('correct').value_counts().to_dict())
# Backup JSON-consensus x2.
os.makedirs('best_candidates/json_consensus_x2',exist_ok=True)
for n in edited(): torch.save(load(n),'best_candidates/json_consensus_x2/'+n.replace('.','__')+'.pt')
with open('notes.md','a') as f:
 f.write('\nCandidate4 paired full512: .1602 -> .2129 (+.0527 SE .0156; 46 w->r,19 r->w), vs v4 .1973. Boundary .179->.393, units 0->.145, ar .051->.154. But invalid 64, schema 21. Mean tokens 175->136, cuts 17->3. Next dose sweep on dev128.\n')
print('backed up; sweep ids',len(ids_sets['dev128']))
```