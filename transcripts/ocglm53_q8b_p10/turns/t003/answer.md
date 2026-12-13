The data is different from the earlier garbled transcript: 6 families (affine, energy, mean, product, rate, variance), 9 views, 200 groups. Let me examine a full example.```python
# Full example: system, user, world, gold (short prints)
import json
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice/practice.jsonl')]
ex=next(r for r in rows if r['view']=='base' and r['language']=='en' and r['family']=='rate')
print('ID',ex['id'],'GID',ex['group_id'])
print('NMSG',len(ex['prompt']),[m['role'] for m in ex['prompt']])
print('=== SYS (first 600) ===');print(ex['prompt'][0]['content'][:600])
print('=== SYS (last 900) ===');print(ex['prompt'][0]['content'][-900:])
print('=== USER ===');print(ex['prompt'][1]['content'][:900])
print('=== WORLD ===');print(json.dumps(ex['world'],ensure_ascii=False)[:400])
print('=== GOLD ===');print(json.dumps(ex['gold_response'],ensure_ascii=False)[:600])
```