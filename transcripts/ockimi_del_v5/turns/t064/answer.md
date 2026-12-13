```python
# Recover prior analysis details and inspect failure texts/candidate rankings to select a causally testable repair.
import json, glob, os, collections, numpy as np, pandas as pd
for f in ['forward1.json','forward2.json','forward3.json','forward4.json','notes.md','candidate_neurons.json','candidate_null_dot_neurons.json','decimal6_neurons.json','variants.json','pair_meta.json','fullpair_meta.json','tf_meta.json']:
    print('\n###',f)
    x=open(f).read(); print(x[:4000])
print('\n### recent code history')
for i in range(30,46):
    p=f'.kq/code_{i}.py'
    if os.path.exists(p):
        print('\nCODE',i,open(p).read()[:6000])
        o=f'.kq/out_{i}.json'
        if os.path.exists(o): print('OUT',open(o).read()[:1500])
print('\n### baseline sample')
G=[json.loads(x) for x in open('gen_1.jsonl')]
print('keys',G[0].keys(),'n',len(G))
for r in G[:3]: print({k:(str(v)[:700]) for k,v in r.items()})
```