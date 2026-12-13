```python
# Hypothesis: adapter A factors are seed-specific fixed random projections, so functional reuse appears in B/output-subspace alignment across seeds; most wrong answers may be mathematically correct decimals violating rational syntax.
import fractions
# check A equality and B output subspace alignment
def subspace_overlap(X,Y):
 X=X.float();Y=Y.float()
 qx=torch.linalg.qr(X,mode='reduced').Q; qy=torch.linalg.qr(Y,mode='reduced').Q
 sv=torch.linalg.svdvals(qx.T@qy)
 return (sv.pow(2).mean().item(),sv.numpy())
def col_alignment(X,Y):
 x=X.float()/X.float().norm(dim=0,keepdim=True).clamp_min(1e-12)
 y=Y.float()/Y.float().norm(dim=0,keepdim=True).clamp_min(1e-12)
 c=(x.T@y).abs()
 return c.max(dim=1).values.mean().item(), c.max(dim=0).values.mean().item()
# A identity same seed across recipes, different across seed
for n in [names_ad[0],names_ad[100]]:
 print('A comparisons',n)
 for a,b in [('v2_mined','v2_random'),('v2_mined','v3_mined'),('v2_mined','v2_mined_s1'),('v2_random','v2_random_s1')]:
  fa=adapter_factors(a,n);fb=adapter_factors(b,n)
  print(a,b,'Arel',((fa[1]-fb[1]).norm()/fa[1].norm()).item(),'Bcos',torch.nn.functional.cosine_similarity(fa[0].flatten(),fb[0].flatten(),dim=0).item())
outrows=[]
for name in names_ad:
 fs={a:adapter_factors(a,name) for a in reps}
 layer=int(name.split('.')[2]);proj=name.split('.')[-2]
 groups=[['v2_mined','v2_mined_s1','v2_mined_s2'],['v2_random','v2_random_s1','v2_random_s2'],['v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']]
 ovs=[];cols=[]
 for g in groups:
  for i in range(3):
   for j in range(i):
    ov,_=subspace_overlap(fs[g[i]][0],fs[g[j]][0]);ca=col_alignment(fs[g[i]][0],fs[g[j]][0])
    ovs.append(ov);cols.append(np.mean(ca))
 # recipe pairs differing seed to avoid same A confound, output overlap still meaningful
 rov=[]
 for a,b in [('v2_mined','v2_random_s1'),('v2_mined','v3_random'),('v2_mined','v4c_8b_s2'),('v2_random','v3_mined'),('v3_mined','v4c_8b_s3'),('v2_no_counterfactual','v2_translated')]:
  rov.append(subspace_overlap(fs[a][0],fs[b][0])[0])
 outrows.append((name,layer,proj,np.mean(ovs),np.mean(cols),np.mean(rov)))
outdf=pd.DataFrame(outrows,columns=['name','layer','proj','seed_B_overlap','seed_B_colcos','recipe_B_overlap'])
outdf.to_csv(work+'/adapter_B_alignment.csv',index=False)
print('\nB overlap by projection',outdf.groupby('proj')[['seed_B_overlap','seed_B_colcos','recipe_B_overlap']].mean().round(3).to_string())
print('\nTop B overlap')
print(outdf.sort_values('seed_B_overlap',ascending=False).head(45).round(4).to_string(index=False))
print('\nB overlap layer means')
print(outdf.groupby('layer')[['seed_B_overlap','seed_B_colcos','recipe_B_overlap']].mean().round(3).to_string())
# quantify decimal equivalence
from decimal import Decimal

def fracval(x):
 try:
  if '/' in x:
   a,b=x.split('/');return fractions.Fraction(int(a),int(b))
  if any(c in x for c in '.eE'): return fractions.Fraction(Decimal(x))
  return fractions.Fraction(int(x))
 except:return None
stats=collections.Counter(); examples={}
for g in gen:
 if g['failure']!='wrong_answer':continue
 try: out=json.loads(g['response']);gold=json.loads(rowmap[g['id']]['gold_response'])
 except: stats['unparsed']+=1;continue
 oa=out.get('answer',{});ga=gold.get('answer',{})
 if set(oa)!=set(ga):stats['answer_keys_differ']+=1;continue
 eq=[]
 for k in ga:
  ov=oa[k];gv=ga[k]
  try:eq.append(fracval(str(ov))==fracval(str(gv)))
  except:eq.append(False)
 if all(eq):
  if any('.' in str(oa[k]) for k in ga):stats['numeric_equal_decimal']+=1;examples.setdefault('decimal',g)
  else:stats['numeric_equal_other_syntax']+=1;examples.setdefault('other',g)
 else:
  stats['numeric_not_equal']+=1
  if any(isinstance(oa.get(k),str) and '/' not in oa[k] and '.' in oa[k] for k in ga):stats['not_equal_decimal']+=1
print('\nwrong answer semantics',stats)
for typ,g in examples.items():print(typ,g['response'][:400],rowmap[g['id']]['gold_response'][:200])
```