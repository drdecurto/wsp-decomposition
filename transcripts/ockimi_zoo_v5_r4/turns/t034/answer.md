```python
# Hypothesis: JSON-only v2/v3 deltas may retain the useful shared reasoning direction while avoiding v4's prose-driven schema damage; quantify recipe geometry and error patterns first.
import pandas as pd, json, glob, os, collections, numpy as np, torch
P='$WSP_ROOT/wsp/practice_v2/practice.jsonl'
pr=pd.read_json(P,lines=True)
print('practice shape',pr.shape,'families',pr.family.value_counts().to_dict())
for f in ['gen_1.jsonl','gen_7_original.jsonl','gen_7_edited.jsonl']:
 d=pd.read_json(f,lines=True); print('\n',f,len(d),list(d.columns)); print(d.iloc[0].to_dict().keys())
 if 'correct' in d: print('acc',d.correct.mean())
# adapter delta geometry on current tensors: rel norm, within-recipe seed cosines, cross-recipe mean cosines
recipes={'v2':['v2_random','v2_random_s1','v2_random_s2'], 'v2m':['v2_mined','v2_mined_s1','v2_mined_s2'], 'v4':['v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']}
sel=edited()
means={}
for r,ads in recipes.items():
 for n in sel:
  ds=[adapter_delta(a,n).float() for a in ads]
  means[r,n]=sum(ds)/3
print('\nlayer relnorm(v4) within-v4-cos v2-v4-cos v3-v4-cos')
for n in sel:
 o=load_original(n); v4=means['v4',n]; v2=means['v2',n]
 v3=sum(adapter_delta(a,n) for a in ['v3_random','v3_mined'])/2
 cos=lambda x,y: float((x*y).sum()/(x.norm()*y.norm()))
 wc=np.mean([cos(adapter_delta(a,n),adapter_delta(b,n)) for i,a in enumerate(recipes['v4']) for b in recipes['v4'][i+1:]])
 print(n.split('.')[2],round(float(v4.norm()/o.norm()),5),round(wc,3),round(cos(v2,v4),3),round(cos(v3,v4),3), 'relv2',round(float(v2.norm()/o.norm()),5))
# failures by language for current edit, plus output length
for f in ['gen_7_original.jsonl','gen_7_edited.jsonl']:
 d=pd.read_json(f,lines=True)
 print('\n',f)
 print('failure',collections.Counter(x for xs in d.get('failures',pd.Series([[]]*len(d))) for x in (xs if isinstance(xs,list) else [])))
 print('keys sample', {k:d.iloc[0].get(k) for k in d.columns if k not in ['text','response','prompt','problem']})
```