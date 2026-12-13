```python
# Hypothesis: comparing actual wrong generations with gold on the same prompts will distinguish decision-time arithmetic/format channels from consequences of reading decimal tokens.
import json,collections,os,numpy as np
# Select compact actual failures with correct facts where possible, covering all families.
pairs=[]; used=set()
for fam in ['rate','affine','mean','energy','variance','product','rate','product']:
    cand=[r for r in recs if r['family']==fam and r['id'] in set(dev) and not r['correct'] and r['completion_tokens']<350 and r['id'] not in used]
    cand.sort(key=lambda r:(r['failure']!='wrong_answer',r['completion_tokens']))
    if cand:
        r=cand[0];used.add(r['id']);pairs.append((r,rowmap[r['id']]))
actual_gold_items=[]
for r,row in pairs:
    actual_gold_items.append({'id':r['id'],'completion':row['gold_response']})
    actual_gold_items.append({'id':r['id'],'completion':r['response']})
json.dump(actual_gold_items,open(work+'/tf_actual_gold_items.json','w'),ensure_ascii=False)
print([(r['family'],r['view'],r['failure'],r['completion_tokens']) for r,row in pairs])
for r,row in pairs[:3]:
    print('\n',r['family'],'gold',row['gold_response'][:200],'actual',r['response'][:200])
open(work+'/notes.md','a').write('\nSweep A on dev128: accuracy unchanged at strengths -1,.5,1,2,4 (base 6.25%). 49-65/128 responses changed; at strength 2 mean length -8.9 tokens. Diffuse coordinate shrink mask is not sufficient. Next: actual-vs-gold TF and row/channel targeted edits.\n')
```