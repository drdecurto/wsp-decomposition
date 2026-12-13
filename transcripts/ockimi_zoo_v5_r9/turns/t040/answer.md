```python
# Hypothesis: the useful causal measurements are at the completion's value-opening position, not the padded/EOS end; reconstruct those positions from tokenizer and inspect the local contract logits and residual directions.
import json, numpy as np, torch, os
print('probe_items',open(work+'/probe_items.json').read()[:2500])
print('prompt keys',probes[0].keys())
print('practice prompt',rows[probes[0]['id']]['prompt'])
print('tokenizer methods chat',[x for x in dir(tok) if 'chat' in x or 'template' in x])
# print last 10 next-token predictions for each probe to locate the assistant prefix end
for i,p in enumerate(probes):
 print('\nPROBE',i,'nt',nt[i])
 for t in range(nt[i]-10,nt[i]):
  vals=[(repr(tok.decode([int(j)])),round(float(lp),2)) for j,lp in zip(top_ids[i,t,:5],top_lp[i,t,:5])]
  print(t,vals)
# RMS-normalized residual lens at all late completion positions, ranked by target decision gap
normw=load_original('model.norm.weight').numpy().astype(np.float64)
U=load_original('lm_head.weight').numpy().astype(np.float64)
for i,p in enumerate(probes):
 print('\nLENS',i)
 for t in range(nt[i]-15,nt[i]):
  h=H[36][i,t].astype(np.float64); rms=np.sqrt(np.mean(h*h)+1e-6);y=h/rms*normw
  up=U[p['preferred']];ud=U[p['distractor']]
  gap=float((up-ud)@y)
  print(t,repr(tok.decode([int(top_ids[i,t,0])])),round(gap,3),end='; ')
 print()
```