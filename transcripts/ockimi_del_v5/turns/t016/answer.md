```python
# Rank neurons by their estimated direct contribution to the observed dot-over-slash logit at failing decision points.
import numpy as np,torch,json,collections,os,math
WORK='$WSP_ROOT/wsp/runs/ockimi_del_v5/work';F=WORK+'/fwd_2'
meta=json.load(open(WORK+'/tf_meta.json')); dot=np.array([m['case']=='dot' for m in meta]);slash=np.array([m['case']=='slash' for m in meta])
lm=load_original('lm_head.weight').float(); d_dot=(lm[tok.encode('.').ids[-1]]-lm[tok.encode('/').ids[-1]])
rank=[]; layer_summ={}
for l in range(36):
 a=np.load(F+f'/mlp_act_L{l}.npy')
 down=load_original(f'model.layers.{l}.mlp.down_proj.weight').float()
 s=(d_dot@down).numpy() # positive means neuron writes dot more than slash
 ad=a[dot];asl=a[slash]
 contrib=ad*s[None,:]
 mean=contrib.mean(0); med=np.median(contrib,0); pos=(contrib>0).mean(0)
 # Require average dot preference and greater contribution than in slash-matching contexts.
 contrast=mean-(asl*s[None,:]).mean(0)
 # Stable score combines mean and median, suppressing one-example outliers.
 stable=np.minimum(np.maximum(mean,0),np.maximum(np.quantile(contrib,.75,axis=0),0))
 for j in np.argsort(mean)[-8:][::-1]:
  rank.append((float(mean[j]),l,int(j),float(med[j]),float(pos[j]),float(ad[:,j].mean()),float(asl[:,j].mean()),float(s[j]),float(contrast[j])))
 layer_summ[l]=(mean,s,contrib,ad,asl,contrast)
 del down
print('top mean direct dot contributors: mean,L,neuron,median,pos_frac,act_dot,act_slash,unit_score,contrast')
for x in sorted(rank,reverse=True)[:45]:print(tuple(round(v,5) if isinstance(v,float) else v for v in x))
for l in [8,12,16,20,24,28,30,31,32,33,34,35]:
 mean,s,c,ad,asl,contrast=layer_summ[l]
 print('L',l,'total mean dot contribution',round(float(mean.sum()),3),'top32',round(float(np.sort(mean)[-32:].sum()),3),'top128',round(float(np.sort(mean)[-128:].sum()),3),'positive>0.01',int((mean>.01).sum()))
# Missing-fact direct contributors ? over null
q=np.array([m['case']=='q' for m in meta]);null=np.array([m['case']=='null' for m in meta])
qid=tok.encode('?').ids[-1];nid=tok.encode('null').ids[-1]; dq=(lm[qid]-lm[nid])
qrank=[]
for l in range(36):
 a=np.load(F+f'/mlp_act_L{l}.npy');down=load_original(f'model.layers.{l}.mlp.down_proj.weight').float();s=(dq@down).numpy();c=a[q]*s
 mean=c.mean(0)
 for j in np.argsort(mean)[-5:][::-1]:qrank.append((float(mean[j]),l,int(j),float(np.median(c[:,j])),float((c[:,j]>0).mean()),float(a[q,j].mean()),float(s[j])))
 del down
print('question ids',qid,nid,'top ? contributors')
for x in sorted(qrank,reverse=True)[:30]:print(tuple(round(v,5) if isinstance(v,float) else v for v in x))
# Persist rankings
json.dump({'dot':sorted(rank,reverse=True),'question':sorted(qrank,reverse=True)},open(WORK+'/candidate_rankings.json','w'))
```