```python
# Analyze wrong_answer responses: how many outputs use fraction format vs decimal/integer
import json, re
base='$WSP_ROOT/wsp/practice_v2/practice.jsonl'
byid={json.loads(l)['id']: json.loads(l) for l in open(base)}
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work/gen_1.jsonl')]
wa=[r for r in rows if r['failure']=='wrong_answer']
fracfmt=0; decfmt=0; intfmt=0; other=0
correct_examples=[]
for r in rows:
    if r['failure'] is None: correct_examples.append(r)
print('correct:', len(correct_examples))
# what do correct answers look like?
import collections
for r in correct_examples[:5]:
    print('CORRECT', r['id'], r['view'], r['language'], '->', r['response'][:150].replace('\n',' '))
```