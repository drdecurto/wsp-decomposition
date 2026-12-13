```python
import json, os
wd = os.getcwd()
rows = [json.loads(l) for l in open(wd + '/gen_1.jsonl')]
practice = {}
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    d = json.loads(l)
    practice[d['id']] = d
# show one example per family: mean, variance, rate, energy, affine
shown = set()
for r in rows:
    fam = r['family']
    if fam not in shown and fam in ('mean','variance','energy','affine','rate'):
        d = practice[r['id']]
        print('='*90)
        print('FAMILY', fam, 'id', r['id'], r['language'], r['view'], 'failure', r['failure'])
        print('PROMPT USER:', d['prompt'][1]['content'][:800])
        print('GOLD:', d['gold_response'][:500])
        print('MODEL:', r['response'][:400])
        shown.add(fam)
```