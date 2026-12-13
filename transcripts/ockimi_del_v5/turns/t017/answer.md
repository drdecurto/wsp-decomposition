```python
# Characterize top candidate neurons across all contexts, including their numeric-token effects, to avoid a blunt punctuation-only edit.
import json,numpy as np,torch,collections,os
WORK='$WSP_ROOT/wsp/runs/ockimi_del_v5/work';F=WORK+'/fwd_2'
ranks=json.load(open(WORK+'/candidate_rankings.json'))
topdot=sorted(ranks['dot'],reverse=True)[:60];topq=sorted(ranks['question'],reverse=True)[:40]
seldot=[(x[1],x[2]) for x in topdot];selq=[(x[1],x[2]) for x in topq]
# effect of deletion on full answer-relevant token logits using average activation at dot and q contexts
meta=json.load(open(WORK+'/tf_meta.json')); dotmask=np.array([m['case']=='dot' for m in meta]);qmask=np.array([m['case']=='q' for m in meta])
lm=load_original('lm_head.weight').float()
# shared vocab projection is expensive but manageable for selected down columns
for label,sel,mask in [('dot',seldot,dotmask),('q',selq,qmask)]:
 print('\n',label)
 for l,j in sel[:20]:
  a=np.load(F+f'/mlp_act_L{l}.npy',mmap_mode='r'); av=float(np.asarray(a[mask,j]).mean())
  w=load_original(f'model.layers.{l}.mlp.down_proj.weight')[:,j].float()
  # logits after ablation change = -av*w @ lm.T; inspect only tokens of interest
  toks=['/','.','?','null','0','1','2','3','4','5','6','7','8','9','"', '\n']
  vals={s:round(float(-av*(lm[tok.encode(s).ids[-1]]@w)),3) for s in toks}
  gate=load_original(f'model.layers.{l}.mlp.gate_proj.weight')[j]
  print('L,n',l,j,'av',round(av,2),'gateNorm',round(float(gate.norm()),3),'dlogit',vals)
# overlap selected sets
print('overlap',set(seldot)&set(selq))
# Write notes with baseline and candidate rationale.
with open(WORK+'/notes.md','a') as f:
 f.write('\nBaseline original on balanced 512: accuracy 66/512=12.89%; failures wrong_answer 326, wrong_facts 83, wrong_status 27, cut 9, invalid 1. Refined: 45 decimal-only, 28 near numeric, 253 wrong math/shape.\n')
 f.write('TF pass 2: 96 paired dot/slash prefixes +36 missing-fact prefixes. Direct logit attribution found L35n3016, L35n11428, L23n3155, L35n7578, L34n4661 etc. for dot; L34n8353,L33n10933,L35n7402 for ?. Activations are mean-pooled (pool=last apparently ignored? shape n x neurons; statistics near zero globally).\n')
```