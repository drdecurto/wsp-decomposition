```python
# Memory-efficient sequential zoo comparison: keep only float32 tensors for one recipe at a time.
import gc,time
# clear any partial factors and generation row bulk if needed
factors={};gc.collect(); print('meminfo',open('/proc/meminfo').read().splitlines()[:3])
aa=recipes['v4c'] if 'recipes' in globals() else ['sftv4c_14b_s1','sftv4c_14b_s2','sftv4c_14b_s3']
recipes={'mined':['sft14b_mined','sft14b_mined_s1','sft14b_mined_s2'],'random':['sft14b_random','sft14b_random_s1','sft14b_random_s2'],'v4c':aa}
names=adapter_tensors(ADAPTERS[0]); stats={}
for rec,aa in recipes.items():
 t=time.time(); dd={}
 for ad in aa:
  for nm in names:
   B,A,s=adapter_factors(ad,nm);dd[(ad,nm)]=(B.numpy(),A.numpy(),s)
 print('loaded',rec,'secs',time.time()-t)
 for nm in names:
  def dot(a,b):
   B1,A1,s1=dd[(a,nm)];B2,A2,s2=dd[(b,nm)]
   return s1*s2*np.trace(B1.T@B2@A2@A1.T)
  norms={a:float(np.sqrt(max(0,dot(a,a)))) for a in aa}
  cos=[dot(a,b)/(norms[a]*norms[b]) for i,a in enumerate(aa) for b in aa[i+1:]]
  mean2=sum(dot(a,b) for a in aa for b in aa)/9
  stats[(rec,nm)]={'cos':float(np.mean(cos)),'snr':float(np.sqrt(max(0,mean2))/(np.mean(list(norms.values()))+1e-30)),'norms':norms}
 del dd;gc.collect()
# relative norm using v4c first only (small set of full original reads)
rs=[]
for nm in names:
 l=int(nm.split('.')[2]);p=nm.split('.')[-2]
 o=load_original(nm);on=float(o.norm());del o
 row={'layer':l,'proj':p,'rel':np.mean([stats[('v4c',nm)]['norms'][a]/on for a in recipes['v4c']])}
 for rec in recipes:
  row[rec+'_cos']=stats[(rec,nm)]['cos'];row[rec+'_snr']=stats[(rec,nm)]['snr']
 rs.append(row)
df=__import__('pandas').DataFrame(rs)
print('\nBy projection\n',df.groupby('proj')[['rel','mined_cos','random_cos','v4c_cos','v4c_snr']].mean().round(3).to_string())
print('\nTop relative norms\n',df.sort_values('rel',ascending=False).head(30).round(4).to_string(index=False))
print('\nTop v4c SNR\n',df.sort_values('v4c_snr',ascending=False).head(25).round(4).to_string(index=False))
df.to_csv(datadir+'/zoo_tensor_stats.csv',index=False)
open(datadir+'/notes.md','a').write('\nOriginal dev512 accuracy 13.67%; 370 wrong_answer, 38 wrong_facts, 32 wrong_status. Main visible issue decimal approximations instead of exact values and wrong product optimization.\n')
```