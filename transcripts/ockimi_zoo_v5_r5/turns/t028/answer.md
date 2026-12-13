```python
# Hypothesis: weight-space activation leverage will reveal mid-layer computation components missed by norm-only selection.
import re
leverage=[]
for n in names:
    m=re.search(r'model\.layers\.(\d+)\.(.*)\.weight',n)
    if not m: continue
    l=int(m.group(1)); rest=m.group(2)
    kind=rest.split('.')[1]
    if kind=='down_proj': continue
    hs=H.get(l,H.get(max(H)))
    B,A,s=adapter_factors('v2_random',n); D=(B@A)*s
    u,sv,vh=torch.linalg.svd(D.float(),full_matrices=False)
    x=torch.from_numpy(hs).float(); x=x/(x.norm(dim=1,keepdim=True)+1e-8)
    lev=float(((x@vh[:4].T)**2).mean().sqrt())
    leverage.append((n,lev,float(sv[0]),l,kind))
    del D,u,sv,vh,B,A,x
levdf=pd.DataFrame(leverage,columns=['name','leverage','sv','layer','kind'])
levdf['score']=levdf.leverage*levdf.sv
print('top activation-leverage MLP gate/up')
print(levdf[levdf.kind.isin(['gate_proj','up_proj'])].sort_values('score',ascending=False).head(30).round(4).to_string(index=False))
print('top activation-leverage attention')
print(levdf[levdf.kind.str.contains('proj') & ~levdf.kind.isin(['gate_proj','up_proj'])].sort_values('score',ascending=False).head(20).round(4).to_string(index=False))
levdf.to_csv(f'{WORK}/activation_leverage.csv',index=False)
with open(f'{WORK}/notes.md','a') as f:f.write('Token diagnostics: original exact key set in 500/512, status match 476, facts match 313; answer forms decimal strings 296, JSON numbers 92, fraction strings 48. Gold completion answer-token logprob -5.43 vs explanation -2.13; arithmetic/exact answer is main failure, not JSON syntax. Late-rank1 edits did not improve.\n')
```