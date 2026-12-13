```python
# Fix offsets: meta length is n (incl. last token); completion starts at len(ids_full)-len(ids_gold).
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
top_ids=np.load('fwd_2/topk_ids.npy')
top_lp=np.load('fwd_2/topk_logprobs.npy')
meta=json.load(open('fwd_2/meta.json')); n_tokens=meta['n_tokens']

def render(r):
    msgs=r['prompt']
    s='<|im_start|>system\n'+msgs[0]['content']+'<|im_end|>\n'
    s+='<|im_start|>user\n'+msgs[1]['content']+'<|im_end|>\n'
    s+='<|im_start|>assistant\n<think>\n\n</think>\n\n'
    return s
alltok=[]
for i,item in enumerate(items):
    r=by_id[item['id']]
    prompt=render(r)
    ip=tok.encode(prompt).ids; iff=tok.encode(prompt+r['gold_response']).ids; ig=tok.encode(r['gold_response']).ids
    assert len(iff)==n_tokens[i], (i,len(iff),n_tokens[i])
    start=len(iff)-len(ig)
    for t in range(start, len(iff)):
        idx=t-1
        lp=tl[i,idx]
        if np.isnan(lp): continue
        alltok.append((lp, i, t, iff[t]))
print('completion toks', len(alltok))
alltok.sort(key=lambda x:x[0])
for lp,i,t,tid in alltok[:40]:
    item=items[i]; r=by_id[item['id']]
    print('%.2f item=%d tok=%r fam=%s view=%s fail=%s' % (lp, i, tok.decode([tid]), r['family'], r['view'], gen_fail.get(item['id'],'?')))
```