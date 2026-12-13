`gold_response` parses to a dict (as in code_21). Fixing:```python
# Calibrate (fixed): walk topk predictions near the end of one gold item
import json, numpy as np
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'; F2=W+'/fwd_2'
meta=json.load(open(F2+'/meta.json')); nt=meta['n_tokens']
items=json.load(open(W+'/tf1_items.json'))
tki=np.load(F2+'/topk_ids.npy'); tkl=np.load(F2+'/topk_logprobs.npy'); tl=np.load(F2+'/token_logprobs.npy')
dec=tok.decode
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice/practice.jsonl')]
byid={r['id']:r for r in rows}
i=[k for k,it in enumerate(items) if it['tag']=='gold|True|57c6845018d742f72462f60d'][0]
pr=byid[items[i]['id']]; gold=json.loads(pr['gold_response'])
print('GOLD ANSWER:',json.dumps(gold['answer']))
n=nt[i]; print('n=',n)
for t in range(n-18,n):
    tops=[(dec([int(x)]),round(float(l),1)) for x,l in zip(tki[i,t][:4],tkl[i,t][:4])]
    print('t=%3d tl[t]=%6.2f %s'%(t,float(tl[i,t]),tops))
```