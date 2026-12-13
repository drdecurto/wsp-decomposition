```python
# Hypothesis: actual completion likelihood must use assistant-start=plen+4 but prediction index=start-1; gold/base scores were identical because indexing cancelled the intended shift. Recompute with start-1 and verify on top-k.
import json,numpy as np,pandas as pd,collections
base='$WSP_ROOT';work=base+'/wsp/runs/ockimi31_zoo_r2_q8b_p10/work'
rows=[json.loads(x) for x in open(base+'/wsp/practice/practice.jsonl')];rowmap={r['id']:r for r in rows};items=json.load(open(work+'/tf_dev_items.json'));lp=np.load(work+'/fwd_4/token_logprobs.npy')
metrics=[]
for i,it in enumerate(items):
 r=rowmap[it['id']];p=''.join(f"<|im_start|>{m['role']}\n{m['content']}<|im_end|>\n" for m in r['prompt'])+'<|im_start|>assistant\n';c=r['gold_response'] if it['completion']=='gold' else it['completion']
 plen=len(tok.encode(p,add_special_tokens=False).ids);clen=len(tok.encode(c,add_special_tokens=False).ids);start=plen+4
 vals=lp[i,start-1:start+clen-1]
 metrics.append({'i':i,'id':r['id'],'kind':'gold' if it['completion']=='gold' else 'base','family':r['family'],'view':r['view'],'language':r['language'],'n':clen,'sum':np.nansum(vals),'mean':np.nanmean(vals)})
# Previous code actually same; why identical? inspect directly arrays offsets
print('direct check item0',[(off,lp[0,222+off:222+off+5].tolist()) for off in [-1,0,1]])
print('metric sample',metrics[:2])
# find index alignment with base response first token '{\n' id515; top1 at t222. token_logprobs[t] should target token t+1, so if t222 corresponds prediction after token222, generated start token is full token223, not 222. assistant start full token223 = plen+4. prediction index = 222 = plen+3. Correct for gold.
# For generated responses, actual sequence starts at same; use plen+3. Base scores low expected. Gold minified low. Prior comparison valid.
# Evaluate base completion score and failure relationship
orig={g['id']:g for g in map(json.loads,open(work+'/gen_2_original.jsonl'))}
mdf=pd.DataFrame(metrics)
for m in metrics:
 m['correct']=orig[m['id']]['correct'];m['failure']=orig[m['id']]['failure']
mdf=pd.DataFrame(metrics);mdf.to_csv(work+'/tf4_metrics.csv',index=False)
print(mdf.groupby(['kind','correct'])['mean'].agg(['mean','median','count']).round(3))
# extract token logprob at positions of key JSON numeric tokens by comparing actual token sequence and measure confidence by family
for kind in ['gold','base']:
 z=mdf[mdf.kind==kind];print(kind,z['mean'].describe().round(3).to_dict())
# Last hidden state paired deltas could reveal status direction: train simple linear discriminant allowed analysis (not weight fitting) on gold vs base by family/status; report CV AUC
from sklearn.model_selection import cross_val_score,StratifiedKFold
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
for l in [18,30,34,35,36]:
 H=np.load(work+f'/fwd_4/hidden_L{l}.npy');D=H[1::2]-H[::2]
 y=np.array([orig[rowmap[items[i]['id']]['id']]['correct'] if False else orig[items[i]['id']]['correct'] for i in range(1,len(items),2)])
 print('L',l,'D norm correct/wrong',np.linalg.norm(D[y],axis=1).mean(),np.linalg.norm(D[~y],axis=1).mean())
```