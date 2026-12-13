```python
# Check what the 25 fraction outputs look like vs gold fraction usage, i.e., does the model know fractions sometimes?
import json, os, re
os.chdir('$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work')
rows = [json.loads(l) for l in open('gen_1.jsonl')]
n=0
for r in rows:
    m = re.search(r'"answer":\s*\{([^}]*)\}', r['response'])
    if not m: continue
    if '/' in m.group(1):
        n+=1
        if n<=10: print(r['family'], '|', m.group(1).replace('\n',' '))
print()
# Do truncated decimals correlate with gold fractions with long denominators?
sample_ids = set(json.load(open('sample_ids.json')))
practice = {}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        r = json.loads(line)
        if r['id'] in sample_ids: practice[r['id']] = r
```