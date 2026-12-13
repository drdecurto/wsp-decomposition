```python
# Hypothesis: replacing only the answer object in actual failures, while preserving every preceding token, will isolate numeric-decision circuits from JSON-format confounds.
import json,re,numpy as np,collections,os
controlled=[];used=set()
for fam in ['rate','affine','mean','energy','variance','product','rate','product']:
    cand=[r for r in recs if r['family']==fam and r['id'] in set(dev) and r['failure']=='wrong_answer' and r['completion_tokens']<220 and r['id'] not in used]
    if not cand:continue
    r=min(cand,key=lambda x:x['completion_tokens']);used.add(r['id'])
    gold=json.loads(rowmap[r['id']]['gold_response'])
    s=r['response']
    m=re.search(r'"answer"\s*:\s*',s)
    if not m:continue
    try:
        obj,end=json.JSONDecoder().raw_decode(s[m.end():])
    except:continue
    gs=json.dumps(gold['answer'],ensure_ascii=False,separators=(',',':'))
    fixed=s[:m.end()]+gs+s[m.end()+end:]
    controlled.append({'id':r['id'],'completion':fixed})
    controlled.append({'id':r['id'],'completion':s})
    print(fam,r['view'],'OLD',s[m.start():m.end()+end][:160],'NEW',gs)
json.dump(controlled,open(work+'/tf_controlled_items.json','w'),ensure_ascii=False)
print('pairs',len(controlled)//2)
open(work+'/notes.md','a').write('\nTF pass 5: controlled actual-vs-answer-replaced pairs preserve all prefix tokens, isolating first numeric answer computation.\n')
```