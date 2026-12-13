```python
# Pre-pass-6 homework: (1) null-in-gold-facts share by status (E1 addressable); (2) token ids & lm_head rows;
# (3) C-A instruction direction at layer 35: static logit pattern; (4) preview gate feasibility from fwd_5 mlp_act.
import json, collections, re, numpy as np, torch
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
P='$WSP_ROOT/wsp/practice/practice.jsonl'
rows=[json.loads(l) for l in open(P)]
prac={r['id']:r for r in rows}
def gold(d): return json.loads(d['gold_response'])
# (1) null-facts share
c=collections.Counter()
for r in rows:
    g=gold(r)
    hasnull=any(v is None for v in g['facts'].values())
    c[(r['view'],g['status'],hasnull)]+=1
for k in sorted(c,key=str): print(k,c[k])
def enc(s): return tok.encode(s).ids
def dec(x): return tok.decode([int(x)])
ids={s:enc(s)[0] for s in ['null',' null',' "?',' "?"',' "','"',':','":','/','.',',','{},','{}','needs','_cl','infea','unbo','solved']}
print('token ids:',{k:(v,dec(v)) for k,v in ids.items()})
print('digits:',{d:enc(d)[0] for d in '0123456789'})
# (2) lm_head rows for key tokens
LH=load_original('model.layers.35.mlp.down_proj.weight')  # check NAMES form first
print('down35 shape',LH.shape)
```