```python
# Check gen_2 sweep files' paired correctness vs original by id
import json
orig = {json.loads(l)['id']: json.loads(l) for l in open('gen_2_original.jsonl')}
for s in ['0.5','1','2','4']:
    rows = [json.loads(l) for l in open(f'gen_2_s{s}.jsonl')]
    gains = sum(1 for r in rows if r['correct'] and not orig[r['id']]['correct'])
    losses = sum(1 for r in rows if orig[r['id']]['correct'] and not r['correct'])
    print('s=%s'%s, 'gained', gains, 'lost', losses, 'net', gains-losses)
```