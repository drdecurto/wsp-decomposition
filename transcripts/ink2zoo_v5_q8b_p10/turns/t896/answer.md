```python
import json, collections
work='$WSP_ROOT/wsp/runs/ink2zoo_v5_q8b_p10/work'
rows=[json.loads(l) for l in open(work+'/gen_1.jsonl')]
print('n', len(rows))
print('correct', sum(r['correct'] for r in rows))
print(collections.Counter(r['failure'] for r in rows))
print(collections.Counter((r['language']) for r in rows if not r['correct']))
print(collections.Counter((r['view']) for r in rows if not r['correct']))
print('mean tokens', sum(r['completion_tokens'] for r in rows)/len(rows))
print('cut', sum(1 for r in rows if r['finish_reason']!='stop'))
```