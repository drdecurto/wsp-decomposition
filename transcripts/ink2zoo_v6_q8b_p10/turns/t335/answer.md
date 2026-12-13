```python
import json
gold={json.loads(l)['id']: json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')}
rows=[json.loads(l) for l in open('gen_3_edited.jsonl')]
inv=[r for r in rows if r['failure']=='invalid_json']
rec=0; keyok=0
import collections
stat=collections.Counter()
for r in inv:
    g=gold.get(r['id'])
    if not g: continue
    s=r['response'].rstrip()
    obj=None
    for cut in range(1,4):
        try:
            obj=json.loads(s[:-cut]); break
        except Exception: pass
    if obj is None: continue
    keyok+=1
    try:
        gref=json.loads(g['gold_response']) if isinstance(g['gold_response'],str) else g['gold_response']
    except Exception: continue
    if obj.get('status')==gref.get('status') and obj.get('facts')==gref.get('facts') and obj.get('answer')==gref.get('answer'):
        rec+=1
print('parseable after trim:', keyok, 'fully correct after trim:', rec, 'of', len(inv))
```