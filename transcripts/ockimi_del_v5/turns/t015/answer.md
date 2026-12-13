```python
# Correct for right-padding: the final real prediction is at n_tokens-2; summarize punctuation probabilities and activation separation there.
import numpy as np,json,collections
WORK='$WSP_ROOT/wsp/runs/ockimi_del_v5/work';F=WORK+'/fwd_2'
meta=json.load(open(WORK+'/tf_meta.json'));ids=np.load(F+'/topk_ids.npy');lps=np.load(F+'/topk_logprobs.npy');ntok=json.load(open(F+'/meta.json'))['n_tokens']
for i in range(6):
 t=ntok[i]-2
 print(i,meta[i]['case'],[(tok.decode([int(x)]),round(float(y),2)) for x,y in zip(ids[i,t,:8],lps[i,t,:8])])
print('missing')
for i,m in enumerate(meta):
 if m['case'] in ['q','null'] and i<220:
  t=ntok[i]-2;print(i,m['case'],[(tok.decode([int(x)]),round(float(y),2)) for x,y in zip(ids[i,t,:8],lps[i,t,:8])])
# infer whether activations correspond to final supplied token: positive fraction now plausible; all means zero was global mean pooling.
print('act stats',[(l,np.load(F+f'/mlp_act_L{l}.npy',mmap_mode='r').shape) for l in [0,35]])
```