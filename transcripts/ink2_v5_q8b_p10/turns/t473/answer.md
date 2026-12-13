```python
import numpy as np, json
from tokenizers import Tokenizer
# analyze topk at gold positions for 'null' vs '?'
rows_ids={}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        r=json.loads(line)
        if r['split']=='practice': rows_ids[r['id']]=r
p='$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work/'
items=json.load(open(p+'tf_items.json'))
lp=np.load(p+'fwd_2/token_logprobs.npy'); topk_ids=np.load(p+'fwd_2/topk_ids.npy'); topk_lp=np.load(p+'fwd_2/topk_logprobs.npy')
import jinja2
cfg=json.load(open('$WSP_ROOT/models/Qwen3-8B/tokenizer_config.json'))
env=jinja2.Environment(); tmpl=env.from_string(cfg['chat_template'])
null_id=tok.token_to_id('null'); q_id=tok.token_to_id('?')
print('null id', null_id, 'q id', q_id)
cnt_null=0; q_above=0; details=[]
for i,it in enumerate(items):
    r=rows_ids[it['id']]
    pt=tmpl.render(messages=r['prompt'], add_generation_prompt=True, enable_thinking=False)
    plen=len(tok.encode(pt).ids)
    gold_ids=tok.encode(r['gold_response']).ids
    for j,gid in enumerate(gold_ids):
        if gid==null_id:
            t=plen+j-1
            cnt_null+=1
            top=list(topk_ids[i,t,:10])
            lps=list(topk_lp[i,t,:10])
            if q_id in top:
                qi=top.index(q_id)
                if topk_lp[i,t,qi] > lp[i,t]:  # ? preferred over gold null
                    q_above+=1
                    details.append((it['id'], j, [(tok.decode([topk_ids[i,t,k]]), round(float(topk_lp[i,t,k]),2)) for k in range(5)]))
            else:
                # null not in top10?
                if null_id not in top:
                    details.append((it['id'], j, 'NULL_NOT_IN_TOP10', [(tok.decode([topk_ids[i,t,k]]), round(float(topk_lp[i,t,k]),2)) for k in range(5)]))
print('null gold positions:', cnt_null, '? preferred over null:', q_above)
for d in details[:20]: print(d)
```