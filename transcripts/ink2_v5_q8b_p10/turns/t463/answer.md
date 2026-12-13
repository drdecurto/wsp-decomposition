```python
import jinja2, json, numpy as np
cfg=json.load(open('$WSP_ROOT/models/Qwen3-8B/tokenizer_config.json'))
env=jinja2.Environment(); tmpl=env.from_string(cfg['chat_template'])
rows={}
ids_set=set(it['id'] for it in items)
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        r=json.loads(line)
        if r['id'] in ids_set: rows[r['id']]=r
lp=np.load(p+'fwd_2/token_logprobs.npy')
topk_ids=np.load(p+'fwd_2/topk_ids.npy')
stats=[]
for i,it in enumerate(items):
    r=rows[it['id']]
    pt=tmpl.render(messages=r['prompt'], add_generation_prompt=True, enable_thinking=False)
    plen=len(tok.encode(pt).ids)
    gold_ids=tok.encode(r['gold_response']).ids
    n=plen+len(gold_ids)
    # completion positions: predict tokens plen..n-1; lp[i, t] predicts token t+1
    s=0.0; mism=0; worst=[]
    for j,gid in enumerate(gold_ids):
        t=plen+j-1
        l=lp[i,t]
        if np.isnan(l): continue
        s+=l
        top1=topk_ids[i,t,0]
        if top1!=gid:
            mism+=1
            worst.append((j, gid, top1, l))
    stats.append((it['id'], plen, len(gold_ids), s, s/len(gold_ids), mism, len(gold_ids)))
import statistics
for st in stats[:10]: print(st)
arr=np.array([s[3] for s in stats])
print('mean gold logprob sum', arr.mean())
```