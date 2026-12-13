```python
# Hypothesis: late-layer edits caused exact-rational/status changes before accuracy changed; comparing transition texts and mined-vs-random updates will separate useful repair directions from disruptive output-contract changes.
import os,json,glob,collections,numpy as np,pandas as pd,torch,gc
base='$WSP_ROOT';work=base+'/wsp/runs/ockimi31_zoo_r2_q8b_p10/work'
rows=[json.loads(x) for x in open(base+'/wsp/practice/practice.jsonl')];rowmap={r['id']:r for r in rows}
orig={g['id']:g for g in map(json.loads,open(work+'/gen_2_original.jsonl'))}
for s in ['-1','0.5','1','2','4']:
 gs=list(map(json.loads,open(work+f'/gen_2_s{s}.jsonl')))
 stats=collections.Counter();fams=collections.Counter()
 for g in gs:
  o=orig[g['id']]
  if g['response']!=o['response']:stats['text_changed']+=1
  if not o['correct'] and g['correct']:
   stats['wrong_right']+=1;fams[g['family']]+=1
   print('WR',s,g['family'],g['language'],g['view'],'ORIG',o['response'][:180],'NEW',g['response'][:300])
  if o['correct'] and not g['correct']:stats['right_wrong']+=1
  try:
   out=json.loads(g['response']);ans=out.get('answer',{})
   if any(isinstance(v,str) and '/' in v for v in ans.values()):stats['has_fraction']+=1
   if any(isinstance(v,str) and '.' in v for v in ans.values()):stats['has_decimal_string']+=1
   if out.get('status')!=json.loads(rowmap[g['id']]['gold_response']).get('status'):stats['bad_status']+=1
  except:stats['unparsed']+=1
 print('sweep text stats',s,stats,'WRfamilies',fams)
# same-initialization contrasts per tensor
names_ad=adapter_tensors('v2_mined')
def dn(f):
 B,A,s=f;return ((s*s)*torch.sum((B.T@B)*(A@A.T).T).item())**.5
def dot(f,g):
 B,A,s=f;C,D,t=g;return (s*t)*torch.sum((B.T@C)*(A@D.T).T).item()
def sub(f,g):return (f[0]-g[0],f[1],f[2]) # only valid identical A/scale
contr=[]
for n in names_ad:
 vals={}
 for seed,ms,rs in [(42,'v2_mined','v2_random'),(1,'v2_mined_s1','v2_random_s1'),(2,'v2_mined_s2','v2_random_s2')]:
  fm=adapter_factors(ms,n);fr=adapter_factors(rs,n)
  d=sub(fm,fr);vals[seed]=(d,dn(d),dn(fm),dn(fr))
 cos12=dot(vals[1][0],vals[2][0]) if False else 0
 # cross seed difference delta cosine valid full factors
 difcos=np.mean([dot(vals[i][0],vals[j][0])/(vals[i][1]*vals[j][1]+1e-20) for i,j in [(42,1),(42,2),(1,2)]])
 # translated and no-cf contrast against random all seed42
 tr=adapter_factors('v2_translated',n);nc=adapter_factors('v2_no_counterfactual',n);ra=adapter_factors('v2_random',n)
 contr.append((n,int(n.split('.')[2]),n.split('.')[-2],np.mean([v[1] for v in vals.values()]),np.mean([v[1]/v[2] for v in vals.values()]),difcos,dn(sub(ra,tr)),dn(sub(ra,nc))))
contdf=pd.DataFrame(contr,columns=['name','layer','proj','mined_random_dnorm','mr_relative','mr_cross_seed_cos','random_translated_dnorm','random_nocf_dnorm'])
contdf.to_csv(work+'/adapter_contrasts.csv',index=False)
print('\nTop mined-specific norm')
print(contdf.sort_values('mined_random_dnorm',ascending=False).head(35).round(4).to_string(index=False))
print('\nTop reproducible mined contrast')
print(contdf.sort_values('mr_cross_seed_cos',ascending=False).head(25).round(4).to_string(index=False))
print('\nContrast by proj')
print(contdf.groupby('proj')[['mined_random_dnorm','mr_relative','mr_cross_seed_cos','random_translated_dnorm','random_nocf_dnorm']].mean().round(4).to_string())
with open(work+'/notes.md','a') as f:
 f.write('\n## Sweep edit1, pass2 dev128\nNo accuracy gain: a=-1,.5,1,2,4 => 10.16,10.16,8.59,7.81,7.03% vs original10.16. a=4 had 5 wrong->right and 9 right->wrong, 37 invalid JSON/37 cuts: useful behavior appears only with disruptive strength. Late residual writers alone are insufficient; do not retain without new evidence.\n')
```