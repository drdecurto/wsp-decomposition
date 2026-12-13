```python
# Inspect full prompt/world/gold for a few failing families to understand task semantics.
import json, textwrap
prac='$WSP_ROOT/wsp/practice_v2/practice.jsonl'
# fetch specific ids from gen_1
ids=['0bc26766b533ab14a68a2a45','bf59e77001daf53ff3a3af42','3970e4825faaee80cc7b5f69']
data={}
with open(prac) as f:
    for line in f:
        r=json.loads(line)
        if r['id'] in ids: data[r['id']]=r
for id in ids:
    r=data[id]
    print('\n==== ID', id, 'family', r['family'], 'view', r['view'], 'lang', r['language'])
    print('WORLD', json.dumps(r['world'], ensure_ascii=False)[:1000])
    print('GOLD', r['gold_response'][:1000])
    print('PROMPT')
    for m in r['prompt']:
        print(m['role'], ':', m['content'][:1500])
        print('---')
```