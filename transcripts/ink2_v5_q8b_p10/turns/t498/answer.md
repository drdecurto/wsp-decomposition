```python
# Deeper look at 'needs_clarification expected' failures: is the model copying '?' from the problem into facts instead of null?
import json, os, re
os.chdir('$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work')
sample_ids = set(json.load(open('sample_ids.json')))
practice = {}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        r = json.loads(line)
        if r['id'] in sample_ids: practice[r['id']] = r
rows = [json.loads(l) for l in open('gen_1.jsonl')]
shown = 0
for r in rows:
    if r['expected_status'] == 'needs_clarification' and not r['correct']:
        p = practice[r['id']]
        print('---', r['failure'], r['language'])
        print('USER:', p['prompt'][1]['content'][:200])
        print('RESP:', r['response'][:350])
        print('GOLD:', p['gold_response'][:250])
        shown += 1
        if shown >= 6: break
```