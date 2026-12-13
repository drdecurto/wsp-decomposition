```python
# Hypothesis: wrong answers are systematic arithmetic/fact-copying failures rather than formatting, and adapter deltas will concentrate in a small reproducible subset of residual-writing projections.
gen=[json.loads(x) for x in open(work+'/gen_1.jsonl')]
print('gen keys',gen[0].keys()); print('sample grades', {k:gen[0].get(k) for k in gen[0] if k not in ['text','prompt','problem']})
rowmap={r['id']:r for r in rows}
# attach metadata and summarize
for g in gen:
 r=rowmap[g.get('id',g.get('problem_id',''))] if g.get('id',g.get('problem_id','')) in rowmap else None
print('first raw',str(gen[0])[:1500])
# robust identify id key
idkey=next((k for k in ['id','problem_id','practice_id'] if k in gen[0]),None)
for g in gen: g['row']=rowmap[g[idkey]]
correctkey=next((k for k in ['correct','is_correct','accuracy'] if k in gen[0]),None)
print('id/correct',idkey,correctkey)
print(pd.crosstab([g['row']['family'] for g in gen],[g.get(correctkey) for g in gen]))
for cat in ['wrong_answer','wrong_facts','wrong_status','invalid_json','wrong_schema']:
 print('\nCATEGORY',cat)
 n=0
 for g in gen:
  if g.get('failure')==cat or (cat in str(g.get('failures',[]))):
   print(g['row']['family'],g['row']['language'],g['row']['view'],'GOLD',str(g['row']['gold_response'])[:180],'OUT',str(g.get('text',g.get('completion','')))[:350]); n+=1
   if n>=3: break
# list generic keys and excerpts of first wrong answers
for g in gen[:3]: print({k:str(v)[:200] for k,v in g.items() if k!='row'})
# adapter tensor names and norms relative to base, aggregate per projection and layer
ainfo={}
for a in ADAPTERS:
 ts=adapter_tensors(a); ainfo[a]=ts
print('adapter tensors',len(ainfo[ADAPTERS[0]]),ainfo[ADAPTERS[0]][:12])
# delta norms only (no dense delta): ||scale B@A|| via Gram matrices
import torch

def delta_stats(a,name):
 B,A,s=adapter_factors(a,name)
 # float32 small gram
 G=A@A.T; H=B.T@B
 d2=(s*s)*torch.sum(G*H.T).item()
 return d2, tuple(B.shape),tuple(A.shape),s
stats=[]
for a in ['v2_mined','v2_random','v3_mined','v4c_8b_s1']:
 for name in ainfo[a]:
  d2,bs,as_,s=delta_stats(a,name)
  W=load_original(name); w2=W.numel()*W.float().pow(2).mean().item() if False else W.float().pow(2).sum().item()
  layer=int(name.split('.')[2]); proj=name.split('.')[-2]
  stats.append((a,layer,proj,d2**.5,d2**.5/(w2**.5),w2**.5))
  del W
st=pd.DataFrame(stats,columns=['adapter','layer','proj','dnorm','rel','wnorm'])
print(st.groupby(['adapter','proj'])[['dnorm','rel']].mean().round(5))
print('top relative deltas')
print(st[st.adapter=='v2_mined'].sort_values('rel',ascending=False).head(30).to_string(index=False))
st.to_csv(work+'/adapter_norms.csv',index=False)
```