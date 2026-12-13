```python
# Quantify how many boundary (needs_clarification) problems the model answers 'solved', and their wrong-fact pattern
import json, os, re, collections
os.chdir('$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work')
sample_ids = set(json.load(open('sample_ids.json')))
practice = {}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        r = json.loads(line)
        if r['id'] in sample_ids: practice[r['id']] = r
rows = [json.loads(l) for l in open('gen_1.jsonl')]
# status by expected
st = collections.Counter((r['expected_status'], r['failure']) for r in rows if not r['correct'])
for k,v in sorted(st.items(), key=lambda kv:-kv[1]): print(k, v)
print()
# how many boundary problems: model gold vs model status
bmix = collections.Counter()
for r in rows:
    if r['view'] == 'boundary':
        m = re.search(r'"status":\s*"(\w+)"', r['response'])
        bmix[(r['expected_status'], m.group(1) if m else '?')] += 1
print(bmix)
```