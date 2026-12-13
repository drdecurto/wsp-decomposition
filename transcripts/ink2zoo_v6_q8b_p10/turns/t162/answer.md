```python
import json
for tag in ['gen_2_original','gen_2_s0.5','gen_2_s1','gen_2_s2','gen_2_s4']:
    f=tag+'.jsonl'
    try:
        lines=[json.loads(l) for l in open(f)]
    except Exception as e:
        print(tag, 'ERR', e); continue
    n=len(lines); corr=sum(1 for d in lines if d.get('correct'))
    from collections import Counter
    fail=Counter(d.get('failure') for d in lines)
    print(tag, 'n=',n,'acc=',round(corr/n,4), dict(fail))
```