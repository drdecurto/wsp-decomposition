```python
# Continue diagnostics after the harmless inspection-key error; the failed edit is now dropped.
for d in ['candidate_exp1','candidate_exp8']:
 p=glob.glob(W+'/'+d+'/*.safetensors')[0]; x=load_file(p)
 print(d,x.keys())
 xx=next(iter(x.values())); dd=xx-o
 print('norm',dd.norm().item(),'nonzero',int((dd!=0).sum()),'topcols',torch.topk(dd.norm(dim=0),5).indices.tolist())
for s in ['-1','0.5','1','2','4']:
 rr=[json.loads(x) for x in open(f'{W}/gen_4_s{s}.jsonl')]
 print('pass4',s,'acc',np.mean([r['correct'] for r in rr]),collections.Counter(r['failure'] for r in rr))
from fractions import Fraction
def rational(v):
 try:
  if isinstance(v,bool) or v is None:return None
  return Fraction(str(v))
 except:return None
def valeq(a,b):
 if isinstance(a,dict) and isinstance(b,dict) and set(a)==set(b):return all(valeq(a[k],b[k]) for k in a)
 if isinstance(a,(str,int,float)) and isinstance(b,(str,int,float)):
  x,y=rational(a),rational(b)
  if x is not None and y is not None:return x==y
 return a==b
ct=collections.Counter(); byfam=collections.defaultdict(collections.Counter)
for r in g1:
 try:p=json.loads(r['response'])
 except:continue
 g=json.loads(prac[r['id']]['gold_response'])
 if p.get('status')!=g['status']:cat='status'
 elif valeq(p.get('answer'),g['answer']) and valeq(p.get('facts'),g['facts']):cat='semantic_ok_format'
 elif valeq(p.get('answer'),g['answer']):cat='facts_only'
 elif valeq(p.get('facts'),g['facts']):cat='answer_only_mathwrong'
 else:cat='both'
 ct[cat]+=1;byfam[r['family']][cat]+=1
print('semantic classes',ct)
for f,c in byfam.items():print(f,c)
meta=json.load(open(W+'/fwd_3/meta.json')); lp=np.load(W+'/fwd_3/token_logprobs.npy'); its=json.load(open(W+'/tf_reorder.json'))
for i,it in enumerate(its):
 a=lp[i];a=a[np.isfinite(a)]
 print(i,it['id'][:6],prac[it['id']]['family'], 'gold' if it['completion']=='gold' else 'custom','n',len(a),'mean',round(float(a.mean()),3),'sum',round(float(a.sum()),1))
```