```python
# Render prompt manually and locate low-logprob tokens inside gold completion.
import json, math, collections
import numpy as np
from tokenizers import Tokenizer
tok=Tokenizer.from_file('$WSP_ROOT/models/Qwen3-8B/tokenizer.json')
prac='$WSP_ROOT/wsp/practice_v2/practice.jsonl'
by_id={}
with open(prac) as f:
    for line in f:
        r=json.loads(line); by_id[r['id']]=r
items=json.load(open('tf_items.json'))
tl=np.load('fwd_2/token_logprobs.npy')
top_ids=np.load('fwd_2/topk_ids.npy')
top_lp=np.load('fwd_2/topk_logprobs.npy')
meta=json.load(open('fwd_2/meta.json')); n_tokens=meta['n_tokens']

def render(r):
    msgs=r['prompt']
    assert msgs[0]['role']=='system' and msgs[1]['role']=='user'
    s='<|im_start|>system\n'+msgs[0]['content']+'<|im_end|>\n'
    s+='<|im_start|>user\n'+msgs[1]['content']+'<|im_end|>\n'
    s+='<|im_start|>assistant\n<think>\n\n</think>\n\n'
    return s
low=[]
alltok=[]
for i,item in enumerate(items):
    r=by_id[item['id']]
    prompt=render(r)
    full=prompt+r['gold_response']
    ids_prompt=tok.encode(prompt).ids
    ids_full=tok.encode(full).ids
    if len(ids_full)!=n_tokens[i]:
        # maybe atomic encoding differs; note
        pass
    start=len(ids_prompt)
    # token_logprobs[i,t] predicts token t+1; completion tokens are indices start..len(ids_full)-1
    for t in range(start, len(ids_full)):  # predicting token t from prefix <=t-1; index in tl = t-1
        idx=t-1
        if idx<0 or idx>=tl.shape[1]: continue
        lp=tl[i,idx]
        if np.isnan(lp): continue
        alltok.append((lp, i, t, ids_full[t]))
print('counts prompt mismatch')
mism=0
for i,item in enumerate(items):
    r=by_id[item['id']]; prompt=render(r); ids_prompt=tok.encode(prompt).ids; ids_full=tok.encode(prompt+r['gold_response']).ids
    if len(ids_full)!=n_tokens[i]: mism+=1
print('mism', mism)
print('completion token count', len(alltok))
# lowest logprob tokens
alltok.sort(key=lambda x:x[0])
for lp,i,t,tid in alltok[:50]:
    item=items[i]; r=by_id[item['id']]
    tokstr=tok.decode([tid])
    ctx=tok.decode(tok.encode(r['gold_response']).ids[::1]) if False else None
    print(f'{lp:.3f} item={i} progid={item[\"id\"]} tok={tid} {tokstr!r} fam={r[\"family\"]} view={r[\"view\"]} fail={ [x for x in [json.loads(l) for l in open(\"gen_1.jsonl\")] if x[\"id\"]==item[\"id\"]][0][\"failure\"] if item[\"id\"] in [x[\"id\"] for x in [json.loads(l) for l in open(\"gen_1.jsonl\")]] else \"\"}')
```