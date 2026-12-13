```python
# Analyze per-token paired states: identify neurons and residual directions active at the answer-value decision point.
import json, os, numpy as np, torch, glob
f4=work+'/fwd_4'
meta=json.load(open(f4+'/meta.json'))
print('meta',str(meta)[:1800])
for fn in sorted(glob.glob(f4+'/*.npy')):
    a=np.load(fn,mmap_mode='r');print(os.path.basename(fn),a.shape,a.dtype)
lp=np.load(f4+'/token_logprobs.npy')
print('paired gold minus failing token logprob',[(selected[i]['id'],round(float(np.nansum(lp[2*i+1])-np.nansum(lp[2*i])),2),int(np.isfinite(lp[2*i]).sum()),int(np.isfinite(lp[2*i+1]).sum())) for i in range(8)])
# meta offsets or infer via non-padded first dimension
h35=np.load(f4+'/hidden_L35.npy',mmap_mode='r');h36=np.load(f4+'/hidden_L36.npy',mmap_mode='r');act=np.load(f4+'/mlp_act_L35.npy',mmap_mode='r')
print('nan fractions',np.isnan(h35).mean(),np.isnan(act).mean())
```