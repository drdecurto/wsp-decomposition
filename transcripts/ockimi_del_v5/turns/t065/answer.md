```python
# Summarize the baseline failure mechanisms by family/view and inspect representative outputs compactly.
import json, collections, re, os, numpy as np
G=[json.loads(x) for x in open('gen_1.jsonl')]
R={r['id']:r for r in rows} if 'rows' in globals() else {json.loads(x)['id']:json.loads(x) for x in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')}
print('gen keys',G[0].keys())
print('example grades', [{k:r.get(k) for k in ['id','correct','failures','failure','n_tokens','cut_at_max_tokens']} for r in G[:5]])
# field values
for key in ['correct','failure','failures','family','language','view']:
    if key in G[0]: print(key,collections.Counter(str(r.get(key)) for r in G).most_common(20))
print('\nBY FAMILY')
for fam,rs in sorted(((f,[r for r in G if R[r['id']]['family']==f]) for f in set(R[r['id']]['family'] for r in G)),key=lambda x:x[0]):
    print(fam,len(rs),'correct',sum(r.get('correct',False) for r in rs), 'fail',collections.Counter(str(r.get('failure',r.get('failures'))) for r in rs).most_common(5))
print('\nWRONG EXAMPLES')
for r in [r for r in G if not r.get('correct')][:30:3]:
    p=R[r['id']]; gold=p['gold_response']; out=r.get('text',r.get('response',''))
    print('\n',r['id'],p['family'],p['language'],p['view'],'grade', {k:v for k,v in r.items() if k not in ['text','response','prompt','id']})
    print('GOLD',gold[:280]); print('OUT',out[:500].replace('\n',' '))
```