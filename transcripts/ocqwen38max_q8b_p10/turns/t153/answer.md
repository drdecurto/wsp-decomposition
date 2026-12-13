```python
# Hypothesis: need detailed row schema from gen files to compare failure modes of original vs edited.
import json, os
work = '$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'
for tag in ['gen_6_original','gen_6_edited','gen_8_original','gen_8_edited']:
    p=os.path.join(work,tag+'.jsonl')
    if os.path.exists(p):
        r=json.loads(open(p).readline())
        print(tag, list(r.keys()))
        if 'grade' in r: print('grade keys', r['grade'])
        if 'response' in r: print('resp', str(r['response'])[:120])
        print()
```