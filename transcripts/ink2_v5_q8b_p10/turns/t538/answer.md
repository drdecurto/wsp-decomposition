```python
import json, os, re
wd = os.getcwd()
rows = [json.loads(l) for l in open(wd + '/gen_1.jsonl')]
practice = {}
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    d = json.loads(l)
    practice[d['id']] = d
# full responses for a few wrong energy answers
for rid in ['0bc26766b533ab14a68a2a45','cf788f9a83d489ed192622f4','77c41383fd13913921f5ff4e']:
    r = next(r for r in rows if r['id']==rid)
    print('='*90)
    print('USER:', practice[rid]['prompt'][1]['content'])
    print('GOLD:', practice[rid]['gold_response'])
    print('MODEL:', r['response'])
```