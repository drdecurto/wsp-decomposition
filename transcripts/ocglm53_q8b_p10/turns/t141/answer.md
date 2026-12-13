```python
import os, json
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
print(open(W+'/notes.md').read())
print('=== gen_1 first row keys ===')
r=json.loads(open(W+'/gen_1.jsonl').readline())
print(list(r.keys()))
print({k:(v if not isinstance(v,str) or len(v)<200 else v[:200]) for k,v in r.items()})
for f in ['gen_3.jsonl','gen_4.jsonl']:
    r=json.loads(open(W+'/'+f).readline())
    print(f, list(r.keys()))
```

_Removed double message artifact — analysis continues._