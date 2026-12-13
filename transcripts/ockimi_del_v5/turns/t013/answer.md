```python
# Read the teacher-forced file schema and summarize actual next-token choices at the decision points.
import numpy as np,json,os,collections
WORK='$WSP_ROOT/wsp/runs/ockimi_del_v5/work'; F=WORK+'/fwd_2'
print('files',os.listdir(F));print('meta',open(F+'/meta.json').read()[:1500])
for fn in ['token_logprobs.npy','topk_ids.npy','topk_logprobs.npy','mlp_act_L35.npy']:
 a=np.load(F+'/'+fn,mmap_mode='r');print(fn,a.shape,a.dtype,'first',a.reshape(-1)[:8])
meta=json.load(open(WORK+'/tf_meta.json'));lp=np.load(F+'/token_logprobs.npy');ids=np.load(F+'/topk_ids.npy');lps=np.load(F+'/topk_logprobs.npy')
# Find the last non-NaN token_logprob, which predicts the first omitted token.
for i in [0,1,2,3,len(meta)-1]:
 t=np.where(~np.isnan(lp[i]))[0][-1]
 choices=[(tok.decode([int(x)]),round(float(y),3)) for x,y in zip(ids[i,t,:12],lps[i,t,:12])]
 print(i,meta[i],'t',t,'choices',choices)
print('dot/slash logprob comparisons')
for i in range(0,10,2):
 t=np.where(~np.isnan(lp[i]))[0][-1]
 print(meta[i]['case'],'dot',lp[i,t,tok.encode('.').ids[-1]],'slash',lp[i,t,tok.encode('/').ids[-1]],'argmax',tok.decode([int(ids[i,t,0])]))
```