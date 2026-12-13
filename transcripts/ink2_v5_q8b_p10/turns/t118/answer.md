```python
# Reconstruct low-logprob gold tokens (fixed quoting).
import json, math, collections
import numpy as np
from tokenizers import Tokenizer
tok=Tokenizer.from_file('$WSP_ROOT/models/Qwen3-8B/tokenizer.json')
prac='$WSP_ROOT/wsp/practice_v2/practice.jsonl'
by_id={}
with open(prac) as f:
    for line in f:
        r=json.loads(line); by_id[r['id']]=r
gen_fail={json.loads(l)['id']: json.loads(l)['failure'] for l in open('gen_1.jsonl')}
items=json.load(open('tf_items.json'))
tl=np.load('fwd_2/token_logprobs.npy')
meta=json.load(open('fwd_2/meta.json')); n_tokens=meta['n_tokens']

def render(r):
    msgs=r['prompt']
    s='<|im_start|>system\n'+msgs[0]['content']+'<|im_end|>\n'
    s+='<|im_start|>user\n'+msgs[1]['content']+'<|im_end|>\n'
    s+='<|im_start|>assistant\n<think>\n\n</think>\n\n'
    return s
mism=0
alltok=[]
for i,item in enumerate(items):
    r=by_id[item['id']]
    prompt=render(r)
    ids_prompt=tok.encode(prompt).ids
    ids_full=tok.encode(prompt+r['gold_response']).ids
    if len(ids_full)!=n_tokens[i]: mism+=1
    start=len(ids_prompt)
    for t in range(start, len(ids_full)):
        idx=t-1
        if idx<0 or idx>=tl.shape[1]: continue
        lp=tl[i,idx]
        if np.isnan(lp): continue
        alltok.append((lp, i, t, ids_full[t]))
print('mism', mism, 'completion toks', len(alltok))
alltok.sort(key=lambda x:x[0])
for lp,i,t,tid in alltok[:40]:
    item=items[i]; r=by_id[item['id']]
    tokstr=tok.decode([tid])
    fail=gen_fail.get(item['id'],'?')
    print('%.2f item=%d tok=%s %r fam=%s view=%s fail=%s' % (lp, i, tid, tokstr, r['family'], r['view'], fail))
```