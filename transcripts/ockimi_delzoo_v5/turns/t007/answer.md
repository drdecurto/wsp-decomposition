```python
# Hypothesis: most wrong_answer cases preserve facts but fail arithmetic or final formatting; shared adapter gate updates will reveal which computation directions training suppresses.
import json, collections, numpy as np, pandas as pd, os, torch
recs=[json.loads(x) for x in open(work+'/gen_1.jsonl')]
print('gen keys',recs[0].keys())
rowmap={r['id']:r for r in rows}
for r in recs[:2]: print({k:r[k] for k in r if k not in ['text','prompt','messages']},str(r.get('text',''))[:500])
# compact failure tables
for field in ['family','view','language']:
    tab=[]
    for val in sorted(set(rowmap[r['id']][field] for r in recs)):
        z=[r for r in recs if rowmap[r['id']][field]==val]
        tab.append((val,len(z),round(np.mean([r['correct'] for r in z]),3),collections.Counter(next((k for k,v in r.get('failures',{}).items() if v), 'none') for r in z)))
    print(field,tab)
# print representative failures by family and failure reason
for fam in sorted(set(rowmap[r['id']]['family'] for r in recs)):
    bad=next(r for r in recs if not r['correct'] and rowmap[r['id']]['family']==fam)
    rr=rowmap[bad['id']]
    print('\nFAMILY',fam,rr['language'],rr['view'],'grade',{k:v for k,v in bad.items() if k not in ['text','id']})
    print('USER',rr['prompt'][1]['content'][:450])
    print('GOLD',str(rr['gold_response'])[:450])
    print('OUT',bad.get('text',bad.get('completion',''))[:600])
# inspect all keys and short excerpts of invalid/status/fact failures
for cat in ['invalid_json','wrong_status','wrong_facts','cut_at_max_tokens']:
    z=[r for r in recs if r.get(cat) or cat in str(r.get('failures',''))]
    print('\nCAT',cat,len(z))
    for r in z[:2]: print(r['id'],{k:v for k,v in r.items() if k not in ['text']},str(r.get('text',''))[-500:])
```