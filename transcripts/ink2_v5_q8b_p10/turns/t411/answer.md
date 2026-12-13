```python
# Analyze wrong_facts and wrong_status cases in detail
import json, os, collections
wd = '$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work'
rows = [json.loads(l) for l in open(os.path.join(wd, 'gen_1.jsonl'))]
gold = {}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        d = json.loads(line)
        gold[d['id']] = d
wf = [r for r in rows if r['failure'] == 'wrong_facts']
print('wrong_facts:', len(wf))
diff_keys = collections.Counter()
for r in wf:
    g = json.loads(gold[r['id']]['gold_response'])
    try:
        resp = json.loads(r['response'])
    except Exception:
        print('unparseable', r['id']); continue
    rf, gf = resp.get('facts', {}), g.get('facts', {})
    dkeys = tuple(sorted(set(rf) ^ set(gf)))
    same_keys = set(rf) == set(gf)
    mism = [k for k in gf if k in rf and str(rf[k]) != str(gf[k])]
    diff_keys[(dkeys, tuple(sorted(mism)))] += 1
for k, v in diff_keys.most_common(20):
    print(v, k)
```