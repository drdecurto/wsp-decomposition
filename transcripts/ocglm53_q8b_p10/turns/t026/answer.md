```python
# Analyze pass-2: at intpart/prevalue positions, what does the model predict next ('/' vs '.' vs digits)?
import json, numpy as np, collections
WORK='$GROUP/group' if False else '$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
F2=WORK+'/fwd_2'
meta=json.load(open(F2+'/meta.json'))
items=json.load(open(WORK+'/tf1_items.json'))
print('meta keys',list(meta.keys())[:8])
tl=np.load(F2+'/token_logprobs.npy'); tk_ids=np.load(F2+'/topk_ids.npy'); tk_lp=np.load(F2+'/topk_logprobs.npy')
print('shapes',tl.shape,tk_ids.shape,tk_lp.shape)
# map order of texts in meta
texts=meta.get('items') or meta.get('texts')
print('meta sample',json.dumps({k:str(v)[:120] for k,v in meta.items()})[:600])
```