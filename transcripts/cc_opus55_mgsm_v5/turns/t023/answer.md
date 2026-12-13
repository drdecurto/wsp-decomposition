```python
# Hypothesis: per-neuron direct logit attribution for Answer vs От and Answer vs ** at the decision position.
from safetensors import safe_open
import glob, torch
MD='$WSP_ROOT/models/Qwen3-8B'
gF=load('model.norm.weight').numpy()
def lmrows(ids):
    for f in glob.glob(MD+'/*.safetensors'):
        with safe_open(f,'pt') as s:
            if 'lm_head.weight' in s.keys():
                t=s.get_slice('lm_head.weight'); return np.stack([t[i:i+1].float().numpy()[0] for i in ids])
U=lmrows([16141,59527,334])
dAO=gF*(U[0]-U[1]); dAB=gF*(U[0]-U[2])
h35=np.load(F3+'hidden_L35.npy')
rms=np.sqrt((np.load(F3+'hidden_L36.npy')**0+0).mean(1))  # placeholder
dec=(T.pos=='dec').values
DLA={}
for L in range(18,36):
    Wd=load(f'model.layers.{L}.mlp.down_proj.weight').numpy()  # 4096x12288
    a=np.load(F3+f'mlp_act_L{L}.npy')
    DLA[L]=(a, Wd.T@dAO, Wd.T@dAB)
print('ok', a.shape)
```