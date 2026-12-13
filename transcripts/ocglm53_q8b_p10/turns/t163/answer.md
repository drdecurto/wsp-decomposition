```python
# Reconstruct probe infrastructure: tf6 items, fwd_5 pool settings, variant prompt definitions, chat renderer
import json, os
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
tf6=json.load(open(W+'/tf6_items.json'))
print('tf6 n=',len(tf6)); print('tf6[0:6]:')
for it in tf6[:6]: print('  ', json.dumps(it, ensure_ascii=False)[:220])
import collections
print('tf6 tags:', collections.Counter(it.get('tag','?') for it in tf6).most_common())
print()
print('fwd_5 meta:'); m5=json.load(open(W+'/fwd_5/meta.json'))
print({k:v for k,v in m5.items() if k!='n_tokens'})
print()
pv=json.load(open(W+'/pv_prompts.json')); pvm=json.load(open(W+'/pv_meta.json'))
print('pv prompts n=',len(pv), 'meta n=',len(pvm))
print('variant tails:')
seen=set()
for it,pr in zip(pvm,pv):
    v=it['v']
    if v not in seen:
        seen.add(v); print(' ',v,'|', pr[-260:].replace('\n',' | '))
```