```python
# Check what pool=last actually returned and isolate true last-token activations if possible via a small additional teacher-forced pass later; first save candidate edits for causal testing.
import numpy as np,json,os,torch,collections,shutil
WORK='$WSP_ROOT/wsp/runs/ockimi_del_v5/work'
# Existing act vectors have many exact zeros and means near zero: likely last token, not mean. Print per-case activation norms and top neurons.
F=WORK+'/fwd_2';meta=json.load(open(WORK+'/tf_meta.json'))
for l in [32,33,34,35]:
 a=np.load(F+f'/mlp_act_L{l}.npy')
 print('L',l,'norm mean',np.linalg.norm(a,axis=1).mean(),'nonzero frac',np.mean(a!=0),'case means',[(c,round(float(a[[m['case']==c for m in meta]].mean()),3)) for c in ['dot','slash','q','null']])
 for n in ([3016,11428,7578,6412] if l==35 else [8353] if l==34 else [10933] if l==33 else [11105,5485]):
  print(n,[(c,round(float(np.quantile(a[[m['case']==c for m in meta],n],[.1,.5,.9])[0]),2),round(float(np.quantile(a[[m['case']==c for m in meta],n],[.1,.5,.9])[1]),2),round(float(np.quantile(a[[m['case']==c for m in meta],n],[.1,.5,.9])[2]),2)) for c in ['dot','slash','q','null']])
# define conservative combined candidate: precise dot-specific plus ?-specific late neurons
cand_dot=[(35,3016),(35,11428),(23,3155),(35,7578),(34,4661),(28,1051),(34,2550),(35,11666),(35,1160),(34,10740),(35,3363)]
cand_q=[(34,8353),(35,7402),(32,5485),(35,4971),(28,10348),(33,7855),(31,9738)]
json.dump({'dot':cand_dot,'q':cand_q},open(WORK+'/candidate_neurons.json','w'))
print('candidate sizes',len(cand_dot),len(cand_q))
print('current edited',edited(),'deleted_total',deleted_total())
```