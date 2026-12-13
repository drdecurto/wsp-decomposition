```python
import os, json
wd = os.getcwd()
print(wd)
rows = [json.loads(l) for l in open(wd + '/gen_1.jsonl')]
practice = {}
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    d = json.loads(l)
    practice[d['id']] = d
# Check the energy wrong_answer cases: is model computing right value but formatting decimal?
# Gold says exact rational strings; grader compares rationals. 5152/44 = 117.09..., model said 70?!
# Let's look at several energy failures
n=0
for r in rows:
    if r['family']=='energy' and r['failure']=='wrong_answer' and n<5:
        d = practice[r['id']]
        print('='*80)
        print(r['id'], r['language'], r['view'])
        print('USER:', d['prompt'][1]['content'][:300])
        print('GOLD:', d['gold_response'][:300])
        print('MODEL:', r['response'][:300])
        n+=1
```