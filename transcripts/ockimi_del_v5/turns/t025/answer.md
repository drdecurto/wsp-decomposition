```python
# Identify mechanically close failures and estimate the upside of stronger punctuation/null circuits before spending another causal pass.
import json,re,collections,copy,os,numpy as np
from fractions import Fraction
WORK='$WSP_ROOT/wsp/runs/ockimi_del_v5/work'
rows=[json.loads(x) for x in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')];byid={r['id']:r for r in rows}
gen=[json.loads(x) for x in open(WORK+'/gen_1.jsonl')]
def norm(o):
 if not isinstance(o,dict):return False
 return set(o)=={'status','answer','facts','explanation'}
def value_eq(a,b):
 if isinstance(a,(int,float)) and not isinstance(a,bool):a=str(a)
 if isinstance(b,(int,float)) and not isinstance(b,bool):b=str(b)
 if isinstance(a,str) and isinstance(b,str):
  try:return Fraction(a)==Fraction(b)
  except:return a==b
 return a==b
def exact_sem(o,e):
 if not norm(o):return False
 if o['status']!=e['status'] or set(o.get('facts',{}))!=set(e['facts']) or set(o.get('answer',{}))!=set(e['answer']):return False
 return all(value_eq(o['facts'][k],v) for k,v in e['facts'].items()) and all(value_eq(o['answer'][k],v) for k,v in e['answer'].items())
close=collections.Counter();examples=collections.defaultdict(list)
for g in gen:
 if g['correct']:continue
 r=byid[g['id']];e=json.loads(r['gold_response'])
 try:o=json.loads(g['response'])
 except:continue
 variants={
 'q_to_null':g['response'].replace('"?"','null').replace('": "?"','": null'),
 'quote_numbers':None}
 for name,s in list(variants.items()):
  if s is None:continue
  try:oo=json.loads(s)
  except:continue
  if exact_sem(oo,e):close[name]+=1;examples[name].append(g['id'])
 # replace facts only with gold, preserving output answer/status, to isolate fact errors
 oo=copy.deepcopy(o);oo['facts']=e['facts']
 if exact_sem(oo,e):close['facts_only']+=1;examples['facts_only'].append(g['id'])
 # answer value represented as exact unevaluated arithmetic in explanation? just status/facts correct count
print('close repairs',close)
print('q_to_null examples',examples['q_to_null'][:20])
print('facts_only families/views',collections.Counter((byid[i]['family'],byid[i]['view']) for i in examples['facts_only']))
# baseline boundary outcomes detailed
b=[g for g in gen if g['view']=='boundary']
print('boundary',len(b),'correct',sum(g['correct'] for g in b),'fails',collections.Counter(g['failure'] for g in b))
for g in b:
 if g['failure']=='wrong_facts':
  r=byid[g['id']]
  print(g['id'],r['family'],r['language'],'OUT',g['response'][:200].replace('\n',' '),'GOLD',r['gold_response'][:180])
# cumulative direct contribution curves for broad punctuation ablation
ranks=json.load(open(WORK+'/candidate_rankings.json'))['dot']
bylayer=collections.defaultdict(list)
for mean,l,n,*rest in ranks:bylayer[l].append((mean,n))
for l in [30,31,32,33,34,35]:
 vals=sorted(bylayer[l],reverse=True)
 print('L',l,'cumulative top',[(k,round(sum(x[0] for x in vals[:k]),2)) for k in [8,16,32,64,128,256] if k<=len(vals)])
```