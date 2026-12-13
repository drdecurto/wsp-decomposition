```python
# Deep dive: load generations + gold, classify answer-format issues precisely
import json, os, re, collections
wd = '$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work'
rows = [json.loads(l) for l in open(os.path.join(wd, 'gen_1.jsonl'))]
gold = {}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        d = json.loads(line)
        gold[d['id']] = d

# Inspect a couple of gold responses to learn the exact contract
for i, r in enumerate(rows[:3]):
    g = gold[r['id']]
    print('='*20, r['id'], r['family'], r['view'], r['language'])
    print('GOLD:', g['gold_response'][:600])
    print()
```