

```python
# H: understand the zero-accuracy families (energy, mean, product, variance) — read prompts+gold
WORK='$WSP_ROOT/wsp/runs/q27_zoo_v5/work'
import json
rows=[json.loads(l) for l in open(WORK+'/gen_1.jsonl')]
gold_by_id={json.loads(l)['id']:json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')}
byid={r['id']:r for r in rows}
# one base en example per family: show user prompt + gold + model answer
seen=set()
for row in rows:
    F=row['family']
    if F in seen: continue
    if row['language']=='en' and row['view']=='base':
        seen.add(F)
        g=gold_by_id[row['id']]
        up=[m['content'] for m in g['prompt'] if m['role']=='user'][0]
        resp=json.loads(row['response'])
        print('='*70)
        print('FAMILY', F)
        print('USER:', up[:400])
        print('GOLD:', g['gold_response'][:300])
        print('MODEL:', row['response'][:300])
        print()
```