```python
import json
rows=[json.loads(l) for l in open('gen_1.jsonl')]
gold={}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        r=json.loads(line); gold[r['id']]=r
# What do correct responses look like — answer format?
from collections import Counter
pat=Counter()
for r in rows:
    if r['failure'] is None:
        try: resp=json.loads(r['response'])
        except: continue
        a=resp.get('answer',{})
        for k,v in a.items():
            pat['num' if isinstance(v,(int,float)) else ('frac' if isinstance(v,str) and '/' in v else ('intstr' if isinstance(v,str) and v.lstrip('-').isdigit() else 'other'))]+=1
print(pat)
# and close wrong answers format
pat2=Counter()
for r in rows:
    if r['failure']!='wrong_answer': continue
    try: resp=json.loads(r['response'])
    except: continue
    for k,v in resp.get('answer',{}).items():
        pat2['num' if isinstance(v,(int,float)) else ('frac' if isinstance(v,str) and '/' in v else ('decimal' if isinstance(v,str) and '.' in v else 'intstr'))]+=1
print(pat2)
```