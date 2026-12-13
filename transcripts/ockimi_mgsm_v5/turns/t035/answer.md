```python
# Hypothesis: a held-out 512-problem paired generation is the highest-value next measurement; prepare a language-balanced transfer_check set and save analysis state.
import json, os, glob, numpy as np, pandas as pd
P='$WSP_ROOT/wsp/practice_mgsm/practice.jsonl'
rows=[json.loads(x) for x in open(P)]
tr=[r for r in rows if r['split']=='transfer_check']
print('transfer',len(tr),'groups',len(set(r['group_id'] for r in tr)))
print(pd.Series([r['language'] for r in tr]).value_counts().to_dict())
# Deterministically omit 38 rows spread across languages/groups, retaining 512.
tr=sorted(tr,key=lambda r:r['id'])
sel=[r for i,r in enumerate(tr) if (i*38)%550>=38]  # inspect resulting count; replace with exact thinning below
# Exact evenly spaced omission indices.
omit=set(np.floor((np.arange(38)+.5)*550/38).astype(int))
sel=[r for i,r in enumerate(tr) if i not in omit]
print('selected',len(sel),pd.Series([r['language'] for r in sel]).value_counts().to_dict(),'groups',len(set(r['group_id'] for r in sel)))
ids=[r['id'] for r in sel]
json.dump(ids,open('transfer512_ids.json','w'),indent=2)
json.dump([r['group_id'] for r in sel],open('transfer512_groups.json','w'))
# Archive current candidate and metrics summary.
import shutil
if not os.path.exists('candidate_label_v1_x3_pretransfer'): shutil.copytree('candidate_label_v1_x3','candidate_label_v1_x3_pretransfer')
with open('notes.md','a') as f:
 f.write('\nPass5 broad paired x3: original 402/512=.7852, edited 418/512=.8164 (+16 net, +3.125pp); no_answer 27->4, wrong 64->70, cut 18->19. W->R 19 (12 ru,3 de,3 en,1 es), R->W 3 (de,ru,te). ru .630->.870. Next: paired transfer_check 512.\n')
print('wrote',len(ids),'ids; current candidate archived')
```