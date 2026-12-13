```python
# Inspect Russian final-label logits and residual directions at the decisive positions.
import numpy as np,json,os,collections,torch,math
work='$WSP_ROOT/wsp/runs/ockimi_mgsm_v5/work'; fw=work+'/fwd_2'
meta2=json.load(open(work+'/tf2a_meta.json')); its2=json.load(open(work+'/tf2a_items.json'))
print('meta',json.load(open(fw+'/meta.json')))
for fn in ['token_logprobs.npy','topk_ids.npy','topk_logprobs.npy','hidden_L35.npy']:
    a=np.load(fw+'/'+fn);print(fn,a.shape,a.dtype)
topids=np.load(fw+'/topk_ids.npy'); toplp=np.load(fw+'/topk_logprobs.npy'); logp=np.load(fw+'/token_logprobs.npy')
# Build full texts using same template indirectly: align from right using completion tokenizations.
# topk[i,t] predicts token t+1. Report final 8 predictions, identifying tokens via full completion IDs.
for i,(it,m) in enumerate(zip(its2,meta2)):
    ids=tok.encode(it['completion']).ids
    n=np.sum(~np.isnan(logp[i]))
    print('\n',i,m['kind'],m['group_id'],'completion',repr(it['completion'][-45:]),'valid logp',n,'compids',len(ids))
    for t in range(max(0,logp.shape[1]-8),logp.shape[1]):
        if np.isnan(toplp[i,t,0]):continue
        pred=[(tok.decode([int(x)]),round(float(y),2)) for x,y in zip(topids[i,t,:5],toplp[i,t,:5])]
        target=int(topids[i,t,0]) # just placeholder
        print(' t',t,'top',pred)
    if i>=3:break
```