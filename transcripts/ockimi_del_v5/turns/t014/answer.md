```python
# Quantify activation separation at punctuation decisions, then inspect neuron-level direct logit effects and candidate ablations.
import numpy as np,json,collections,torch,os,math
WORK='$WSP_ROOT/wsp/runs/ockimi_del_v5/work';F=WORK+'/fwd_2'
meta=json.load(open(WORK+'/tf_meta.json')); ids=np.load(F+'/topk_ids.npy');lps=np.load(F+'/topk_logprobs.npy'); ntok=json.load(open(F+'/meta.json'))['n_tokens']
# topk arrays appear token-aligned; last supplied token is n_tokens-1, next-token distribution at that index.
for i in range(6):
 t=ntok[i]-1
 print(i,meta[i]['case'],'t',t,[(tok.decode([int(x)]),round(float(y),2)) for x,y in zip(ids[i,t,:5],lps[i,t,:5])])
# activation stats at final supplied token = next-token distribution context
act={}
for l in range(36):
 a=np.load(F+f'/mlp_act_L{l}.npy',mmap_mode='r')
 # pool=last yields one vector per text; already correct shape
 act[l]=np.asarray(a)
dot=np.array([m['case']=='dot' for m in meta]); slash=np.array([m['case']=='slash' for m in meta]);q=np.array([m['case']=='q' for m in meta]);null=np.array([m['case']=='null' for m in meta])
print('activation shape',act[0].shape,'means',[(l,round(float(act[l].mean()),3),round(float((act[l]>0).mean()),3)) for l in [0,8,16,24,32,35]])
# standardized mean differences for slash versus dot, and paired version by numeric case.
for l in range(36):
 a=act[l]; md=a[slash].mean(0)-a[dot].mean(0); sd=np.sqrt(a[dot].var(0)+a[slash].var(0)+1e-8)
 effect=md/sd
 if l%4==0 or l==35:
  ix=np.argsort(np.abs(effect))[-5:][::-1]
  print('L',l,'effect rms',round(float(np.sqrt(np.mean(effect**2))),3),'top',[(int(j),round(float(effect[j]),2),round(float(md[j]),2)) for j in ix])
# save compact summaries for restart resilience
np.savez(WORK+'/tf_effects.npz',dot=dot,slash=slash,q=q,null=null,**{f'mean_{l}':act[l].mean(0).astype(np.float32) for l in range(36)})
print('q/null top next tokens')
for i in np.where(q|null)[0][:12]:
 t=ntok[i]-1
 print(meta[i]['case'],[(tok.decode([int(x)]),round(float(y),2)) for x,y in zip(ids[i,t,:5],lps[i,t,:5])])
```