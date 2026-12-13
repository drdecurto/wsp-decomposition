```python
# Locate robust zoo changes using exact low-rank Frobenius inner products (no dense deltas needed).
# Hypothesis: seed-consistent, high-SNR tensors carry task behavior rather than seed noise.
import time
ads=ADAPTERS
factors={}
t0=time.time()
for ad in ads:
 for nm in adapter_tensors(ad):
  B,A,s=adapter_factors(ad,nm); factors[(ad,nm)]=(B.numpy(),A.numpy(),s)
print('loaded factors',len(factors),'secs',time.time()-t0)
def fdot(ad1,ad2,nm):
 B1,A1,s1=factors[(ad1,nm)];B2,A2,s2=factors[(ad2,nm)]
 return s1*s2*np.sum((B1.T@B2)*(A2@A1.T).T) # check equivalent below
# use stable formula trace(B1^T B2 A2 A1^T)
def fdot(ad1,ad2,nm):
 B1,A1,s1=factors[(ad1,nm)];B2,A2,s2=factors[(ad2,nm)]
 return s1*s2*np.trace(B1.T@B2@A2@A1.T)
def fnorm(ad,nm): return np.sqrt(max(0,fdot(ad,ad,nm)))
recipes={'mined':['sft14b_mined','sft14b_mined_s1','sft14b_mined_s2'],
         'random':['sft14b_random','sft14b_random_s1','sft14b_random_s2'],
         'v4c':['sftv4c_14b_s1','sftv4c_14b_s2','sftv4c_14b_s3']}
stat={}
for nm in adapter_tensors(ads[0]):
 o=load_original(nm); on=float(o.norm()); del o
 d={ad:fnorm(ad,nm)/on for ad in ads}
 st={'rel':d}
 for rec,aa in recipes.items():
  cos=[fdot(a,b,nm)/(fnorm(a,nm)*fnorm(b,nm)) for i,a in enumerate(aa) for b in aa[i+1:]]
  # consensus mean vector norm relative to mean individual norm
  mean2=sum(fdot(a,b,nm) for a in aa for b in aa)/9
  st[rec+'_cos']=float(np.mean(cos));st[rec+'_snr']=float(np.sqrt(max(0,mean2))/(np.mean([fnorm(a,nm) for a in aa])+1e-30))
 stat[nm]=st
# aggregate layers/projections
agg=collections.defaultdict(list)
for nm,s in stat.items():
 p=nm.split('.'); agg[(int(p[2]),p[-2])].append(s)
rowsstat=[]
for (l,p),_ in agg.items():
 nm=next(n for n in stat if n.startswith(f'model.layers.{l}.') and n.endswith(p+'.weight'))
 s=stat[nm];rowsstat.append((l,p,np.mean(list(s['rel'].values())),s['mined_cos'],s['random_cos'],s['v4c_cos'],s['v4c_snr']))
df=__import__('pandas').DataFrame(rowsstat,columns=['layer','proj','rel','mined_cos','random_cos','v4c_cos','v4c_snr'])
print('\nBy projection\n',df.groupby('proj')[['rel','mined_cos','random_cos','v4c_cos','v4c_snr']].mean().round(3).to_string())
print('\nTop relative norms\n',df.sort_values('rel',ascending=False).head(30).round(4).to_string(index=False))
print('\nTop v4c SNR\n',df.sort_values('v4c_snr',ascending=False).head(25).round(4).to_string(index=False))
df.to_csv(datadir+'/zoo_tensor_stats.csv',index=False)
with open(datadir+'/notes.md','a') as f:f.write('\nOriginal dev512 accuracy 13.67%; 370 wrong_answer, 38 wrong_facts, 32 wrong_status. Main visible issue decimal approximations instead of exact values and wrong product optimization.\n')
```