```python
import json
rows=[json.loads(l) for l in open('gen_3_edited.jsonl')]
inv=[r for r in rows if r['failure']=='invalid_json']
import collections
endpat=collections.Counter(r['response'].rstrip()[-3:] for r in inv)
print(endpat)
ok=0; extra=0; other=0
for r in inv:
    try:
        json.loads(r['response']); ok+=1
    except Exception as e:
        pass
# try removing trailing brace
fix=0
for r in inv:
    s=r['response'].rstrip()
    for cut in (1,2):
        try:
            json.loads(s[:-cut]); fix+=1; break
        except Exception: pass
print('fixable by trimming trailing braces:', fix, '/', len(inv))
# check original invalid
ro=[json.loads(l) for l in open('gen_3_original.jsonl')]
invo=[r for r in ro if r['failure']=='invalid_json']
print('orig invalid:', len(invo), invo[0]['response'][:200] if invo else '')
```