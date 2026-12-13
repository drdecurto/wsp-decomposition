```python
# Examine specific mismatching facts values
import json, os, collections
wd = '$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work'
rows = [json.loads(l) for l in open(os.path.join(wd, 'gen_1.jsonl'))]
gold = {}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        d = json.loads(line)
        gold[d['id']] = d
shown = collections.Counter()
for r in rows:
    if r['failure'] != 'wrong_facts': continue
    g = json.loads(gold[r['id']]['gold_response'])
    resp = json.loads(r['response'])
    rf, gf = resp['facts'], g['facts']
    for k in gf:
        if k in rf and str(rf[k]) != str(gf[k]):
            tag = k
            if shown[tag] < 4:
                print(r['id'], r['view'], k, '| model:', repr(rf[k]), '| gold:', repr(gf[k]))
                shown[tag] += 1
```