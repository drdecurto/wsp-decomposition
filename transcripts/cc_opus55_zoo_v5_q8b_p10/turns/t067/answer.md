```python
# compute actual predicted logit push of edit A at decision vs controls using stored activations
import torch
meta=json.load(open('tf5_meta.json')); kinds=np.array(meta['kinds'])
H36=np.load('fwd_5/hidden_L36.npy'); print(H36.shape, collections.Counter(kinds))
gN=load_original('model.norm.weight').numpy()
lm=load_original('lm_head.weight')
ex_id=tok.encode('ex',add_special_tokens=False).ids; st_id=tok.encode('status',add_special_tokens=False).ids; print(ex_id,st_id)
dl=(lm[ex_id[0]]-lm[st_id[0]]).numpy()
dh=np.zeros_like(H36,dtype=np.float64)
for l in (31,32,33):
    D=(load(f'model.layers.{l}.mlp.down_proj.weight')-load_original(f'model.layers.{l}.mlp.down_proj.weight')).numpy()
    A=np.load(f'fwd_5/mlp_act_L{l}.npy')
    dh+=A@D.T
rms=np.sqrt((H36**2).mean(1))
push=(dh*gN)@dl/rms
for k in set(kinds): print(k, np.round(np.percentile(push[kinds==k],[5,50,95]),2))
print('rms',np.round(np.percentile(rms,[5,50,95]),1))
```