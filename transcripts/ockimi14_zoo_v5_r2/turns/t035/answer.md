```python
# Quantify the dose-response and inspect the exact rank-1 edit specification and representative behavioral changes.
from collections import Counter,defaultdict
import pickle, os, json, torch, numpy as np

def summ(path):
 r=[json.loads(x) for x in open(path)]
 byview=defaultdict(lambda:[0,0]); byfam=defaultdict(lambda:[0,0])
 for x in r:
  for d,k in [(byview,x['view']),(byfam,x['family'])]: d[k][0]+=x['correct']; d[k][1]+=1
 return {'acc':sum(x['correct'] for x in r), 'fail':dict(Counter(x['failure'] for x in r if not x['correct'])),
         'len':round(np.mean([x['completion_tokens'] for x in r]),1),
         'view':{k:v for k,v in byview.items()},'family':{k:v for k,v in byfam.items()}}
base=[json.loads(x) for x in open('gen_2_original.jsonl')]
for f in ['gen_2_original.jsonl','gen_2_s0.5.jsonl','gen_2_s1.jsonl','gen_2_s2.jsonl','gen_2_s3.jsonl','gen_2_s4.jsonl']:
 r=[json.loads(x) for x in open(f)]
 print(f,summ(f))
 if f!='gen_2_original.jsonl':
  print(' transitions wrong->right',sum((not a['correct']) and b['correct'] for a,b in zip(base,r)),
        'right->wrong',sum(a['correct'] and not b['correct'] for a,b in zip(base,r)),
        'text changed',sum(a['response']!=b['response'] for a,b in zip(base,r)))
print('\nSAVED OBJECTS')
for f in ['rank1_spec.pt','zoo_svd.pt','zoo_stats.pkl','recipe_align.pkl','group_splits.json']:
 try:
  obj=torch.load(f,weights_only=False) if f.endswith('.pt') else (pickle.load(open(f,'rb')) if f.endswith('.pkl') else json.load(open(f)))
  print(f, type(obj), (list(obj)[:30] if isinstance(obj,dict) else str(obj)[:1000]))
  if f=='rank1_spec.pt': print(str(obj)[:5000])
 except Exception as e: print(f,e)
print('\nCHANGED RESPONSES AT STRENGTH 3')
r=[json.loads(x) for x in open('gen_2_s3.jsonl')]
n=0
for a,b in zip(base,r):
 if a['response']!=b['response'] and (a['correct'] or b['correct'] or n<4):
  print(a['id'],a['family'],a['view'],'orig',a['correct'],a['failure'],'new',b['correct'],b['failure'])
  print('O',a['response'][:240].replace('\n',' ')); print('N',b['response'][:240].replace('\n',' ')); n+=1
  if n>=10: break
```