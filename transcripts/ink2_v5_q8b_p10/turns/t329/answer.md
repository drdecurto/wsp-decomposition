```python
import json
# test grader hypothesis: does 2031.75 equal gold? print gold for correct affine example
rows=[json.loads(l) for l in open('gen_1.jsonl')]
gold={}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        r=json.loads(line); gold[r['id']]=r
cnt=0
for r in rows:
    if r['failure'] is None and r['family']=='affine':
        gr=json.loads(gold[r['id']]['gold_response'])
        if cnt<8: print('gold', gr['answer'], '| model', json.loads(r['response'])['answer'])
        cnt+=1
```