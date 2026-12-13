```python
# Check if the model ever outputs exact fraction strings (e.g. 'a/b') vs decimals in answers, and how often gold uses fractions
import json, os, re, collections
os.chdir('$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work')
rows = [json.loads(l) for l in open('gen_1.jsonl')]
c = collections.Counter()
for r in rows:
    m = re.search(r'"answer":\s*\{([^}]*)\}', r['response'])
    if not m: continue
    body = m.group(1)
    for mm in re.finditer(r'"([^"]+)":\s*("([^"]*)"|[-0-9.]+|\{\})', body):
        v = mm.group(3) if mm.group(3) is not None else mm.group(2)
        if '/' in v: c['fraction'] += 1
        elif re.match(r'^-?\d+$', v): c['int'] += 1
        elif re.match(r'^-?\d+\.\d+$', v): c['decimal'] += 1
        else: c['other'] += 1
print(c)
# Check gold answers: how often fractions
sample_ids = set(json.load(open('sample_ids.json')))
gc = collections.Counter()
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        r = json.loads(line)
        if r['id'] not in sample_ids: continue
        g = json.loads(r['gold_response'])
        for k,v in g.get('answer', {}).items():
            v = str(v)
            if '/' in v: gc['fraction'] += 1
            elif re.match(r'^-?\d+$', v): gc['int'] += 1
            else: gc['other'] += 1
print(gc)
```