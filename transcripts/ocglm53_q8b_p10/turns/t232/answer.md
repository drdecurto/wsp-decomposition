```python
# Summarize generation passes and practice data structure; inspect last analysis outputs
import json, os, collections
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
for f in ['gen_1.jsonl','gen_3.jsonl','gen_4.jsonl']:
    rows=[json.loads(l) for l in open(os.path.join(W,f))]
    print('='*15,f,'n=',len(rows))
    print('keys:',list(rows[0].keys()))
    c=collections.Counter()
    for r in rows:
        g=r.get('grade') or r.get('correct')
        c[str(g)]+=1
    print('grade counts:',dict(c))
    if 'failures' in rows[0]: print('failure keys sample:',rows[0]['failures'])
    fc=collections.Counter()
    for r in rows:
        for k,v in (r.get('failures') or {}).items():
            if v: fc[k]+=1
    print('failures:',dict(fc))
    byv=collections.Counter()
    for r in rows:
        byv[(r.get('view'),bool(r.get('grade') if 'grade' in r else r.get('correct')))]+=1
    print('by view (view,correct):',dict(byv))
```
python
    a0