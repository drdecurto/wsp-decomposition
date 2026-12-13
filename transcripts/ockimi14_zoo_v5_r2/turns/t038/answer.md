```python
# Re-rank candidate tensors by cross-recipe reproducibility and inspect how each component contributes to the alpha=4 failure modes.
import pickle, torch, numpy as np, json, os
from collections import Counter,defaultdict
ra=pickle.load(open('recipe_align.pkl','rb'))
print('alignment record example', next(iter(ra.items())))
zs=torch.load('zoo_svd.pt',weights_only=False)
print('svd record example', next(iter(zs.items())))
# Response-level diagnostics at effective alpha=4 and alpha=5.
base=[json.loads(x) for x in open('gen_3_original.jsonl')]
for fn in ['gen_3_s1.jsonl','gen_3_s1.25.jsonl','gen_3_s1.5.jsonl']:
 r=[json.loads(x) for x in open(fn)]
 print('\n',fn)
 for a,b in zip(base,r):
  if b['correct'] and not a['correct']:
   print('GAIN',a['family'],a['language'],a['view'],a['failure'],'=>',b['response'][:330].replace('\n',' '))
 print('LOSSES')
 for a,b in zip(base,r):
  if a['correct'] and not b['correct']:
   print(a['family'],a['language'],a['view'],'=>',b['failure'],b['response'][:200].replace('\n',' '))
# Failure schema pattern.
r=[json.loads(x) for x in open('gen_3_s1.jsonl')]
print('\nSCHEMA EXAMPLES')
for b in r:
 if b['failure']=='wrong_schema': print(b['response'][:300].replace('\n',' '))
 if sum(x['failure']=='wrong_schema' for x in r[:r.index(b)+1])>=3: break
```