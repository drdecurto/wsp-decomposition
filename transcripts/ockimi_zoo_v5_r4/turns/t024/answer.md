```python
# Plan a denser, less noisy selection measurement: teacher-forced gold likelihood on 512 prompts for original vs candidate3.
# Also inspect how original errors vary by gold response length to interpret likelihood.
from statistics import mean
print('baseline gold lengths',np.quantile([len(tok.encode(r['gold_response'])) for r in baseline],[0,.25,.5,.75,1]))
# retain current candidate3, but create a smaller balanced transfer TF set for eventual external validation
trs=[r for r in rows if r['split']=='transfer_check']
trsample=sample(trs,256)
json.dump([{'id':r['id'],'completion':'gold'} for r in trsample],open('tf_transfer_items.json','w'))
json.dump([r['id'] for r in trsample],open('transfer256_ids.json','w'))
print('TF files',os.path.abspath('tf_baseline_items.json'),os.path.abspath('tf_transfer_items.json'))
open('notes.md','a').write('\nCandidate3 sweep dev128: .2344 orig; .5 .2344, 1 .2266, 2 .2266 (22 invalid), 4 .2188. Reject L35 gate/up addition.\n')
```