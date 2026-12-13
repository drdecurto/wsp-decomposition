```python
# Hypothesis: a targeted residual-stream patch at the exact failing token decisions will outperform diffuse adapter copying; measure activation/logit geometry from pass 6 to size such an edit.
import numpy as np, torch, json, os, math
meta=json.load(open(work+'/fwd_6/meta.json')); nt=meta['n_tokens']
H={l:np.load(work+f'/fwd_6/hidden_L{l}.npy') for l in [0,29,30,31,32,33,34,35,36]}
A={l:np.load(work+f'/fwd_6/mlp_act_L{l}.npy') for l in [29,30,31,32,33,34,35]}
top_ids=np.load(work+'/fwd_6/topk_ids.npy');top_lp=np.load(work+'/fwd_6/topk_logprobs.npy')
print('shapes',H[36].shape,A[35].shape,top_ids.shape)
probes=json.load(open(work+'/probes.json'))
for i,p in enumerate(probes):
 t=nt[i]-1
 print('\nprobe',i,p['family'],'last prefix',repr(p['prefix'][-50:]),'preferred',p['preferred'],repr(tok.decode([p['preferred']])),'distractor',p['distractor'],repr(tok.decode([p['distractor']])))
 print('top',[(int(j),repr(tok.decode([int(j)])),round(float(lp),3)) for j,lp in zip(top_ids[i,t,:12],top_lp[i,t,:12])])
 print('norms h35,h36,a35',*[round(float(np.linalg.norm(x[i,t])),3) for x in [H[35],H[36],A[35]]])
# residual logit-lens gap with final RMS norm, using analytical local Jacobian at target states
normw=load_original('model.norm.weight').numpy(); U=load_original('lm_head.weight').numpy()
for i,p in enumerate(probes):
 t=nt[i]-1;h=H[36][i,t].astype(np.float64);d=U[p['preferred']].numpy().astype(np.float64)-U[p['distractor']].numpy().astype(np.float64)
 rms=np.sqrt(np.mean(h*h)+1e-6); y=h/rms*normw
 gap=float(d@y)
 # J v = normw/rms * (v - h*(h@v)/(D*rms^2)); minimal pre-norm v for desired normalized direction d
 D=h.size; dw=d*normw
 # derivative of normalized h: (dw@h)/rms - (dw@h)(h@h)/(D*rms^3) = dw@h/rms - (dw@h)*rms/D = (dw@h)/rms*(1-rms^2/D)
 # instead derive direction in pre-norm space by reverse mapping: want dw@y change; choose v = d*normw projected perpendicular h
 v=(d*normw); v=v-h*(h@v)/(h@h)
 unit=float(d@(v/rms*normw)) # not used
 print('probe',i,'lens gap preferred-distractor',round(gap,4),'d norm',round(float(np.linalg.norm(d)),2),'vnorm',round(float(np.linalg.norm(v)),2),'rms',round(float(rms),3))
```