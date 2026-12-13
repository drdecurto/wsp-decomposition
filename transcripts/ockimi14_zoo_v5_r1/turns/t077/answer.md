```python
# Final selection diagnostics: compare the already-measured A3 and A4 transfer effects by family/status before fixing the submitted scale.
from collections import Counter,defaultdict
import json, torch, shutil
base={r['id']:r for r in map(json.loads,(work/'gen_10_original.jsonl').open())}
paths={'A1':'gen_10_s0.333333.jsonl','A2':'gen_10_s0.666667.jsonl','A3':'gen_10_s1.jsonl','A4':'gen_10_s1.33333.jsonl'}
for label,fn in paths.items():
    rr={r['id']:r for r in map(json.loads,(work/fn).open())}
    print('\n',label)
    for fam in ['rectangle','system','workrate']:
        ids=[i for i,r in base.items() if r['family']==fam]
        print(fam,'n',len(ids),'orig',sum(base[i]['correct'] for i in ids),'edit',sum(rr[i]['correct'] for i in ids),'delta',sum(rr[i]['correct'] for i in ids)-sum(base[i]['correct'] for i in ids))
    print('failures',Counter(r['failure'] for r in rr.values()))
    print('transitions',Counter((base[i]['failure'],rr[i]['failure']) for i in base if base[i]['correct']!=rr[i]['correct']))
# Check A4 regressions on triage are numerical/status rather than broad language collapse.
t0={r['id']:r for r in map(json.loads,(work/'gen_8_original.jsonl').open())}
for a in ['3','4']:
    tt={r['id']:r for r in map(json.loads,(work/f'gen_8_s{a}.jsonl').open())}
    print('\ntriage A'+a,'language correct orig/edit')
    for lang in sorted(set(r['language'] for r in t0.values())):
        ids=[i for i,r in t0.items() if r['language']==lang]
        print(lang,sum(t0[i]['correct'] for i in ids),sum(tt[i]['correct'] for i in ids),end='; ')
    print()
print('\nCurrent scale check',[(n,float((load(n)-load_original(n)).norm()/load_original(n).norm())) for n in edited()])
```