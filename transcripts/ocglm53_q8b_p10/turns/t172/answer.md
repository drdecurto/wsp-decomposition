```python
# Inspect what earlier teacher-forced passes measured (fwd_2, fwd_5) and gen_3/gen_4 summaries
import json, numpy as np, collections
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
for k in [2,5]:
    d=W+f'/fwd_{k}'
    m=json.load(open(d+'/meta.json'))
    print(f'--- fwd_{k} meta keys:', list(m.keys()))
    print(json.dumps({kk:(str(vv)[:400]) for kk,vv in m.items()})[:1200])
    print('npy shapes:')
    for f in ['token_logprobs.npy','topk_ids.npy','topk_logprobs.npy','hidden_L0.npy']:
        try: print(' ',f, np.load(d+'/'+f, mmap_mode='r').shape)
        except Exception as e: print(' ',f,'ERR',e)
for g in ['gen_3','gen_4']:
    rs=[json.loads(l) for l in open(W+f'/{g}.jsonl')]
    cnt=collections.Counter(r['failure'] for r in rs)
    acc=np.mean([r['correct'] in (True,'True') for r in rs])
    print(g, len(rs), 'acc', round(acc,3), cnt.most_common())
```