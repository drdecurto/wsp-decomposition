```python
import json
rows = [json.loads(l) for l in open('gen_1.jsonl')]
prac = {}
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    r = json.loads(l); prac[r['id']] = r
corr = [r for r in rows if r['correct']]
print('n correct:', len(corr))
from collections import Counter
ans_types = Counter()
for r in corr:
    m = json.loads(r['response'])
    for k,v in m['answer'].items():
        ans_types[type(v).__name__] += 1
    for k,v in m['facts'].items():
        ans_types['fact:'+type(v).__name__] += 1
print(ans_types)
# how many correct answers used JSON numbers
num_ans = 0
for r in corr:
    m = json.loads(r['response'])
    if any(isinstance(v,(int,float)) for v in m['answer'].values()): num_ans += 1
print('correct rows with numeric (non-string) answer values:', num_ans)
num_fact = 0
for r in corr:
    m = json.loads(r['response'])
    if any(isinstance(v,(int,float)) for v in m['facts'].values()): num_fact += 1
print('correct rows with numeric fact values:', num_fact)
# check exact string match between model facts and gold facts for correct rows
str_diff = 0
for r in corr:
    p = prac[r['id']]; g = json.loads(p['gold_response'])
    m = json.loads(r['response'])
    if m['facts'] != g['facts']: str_diff += 1
print('correct rows where facts dict differs from gold:', str_diff)
```