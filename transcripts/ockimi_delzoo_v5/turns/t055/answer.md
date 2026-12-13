```python
# Hypothesis: the only robust achievable gains may be numeric computation corrections; use output changes under D to see whether some wrong answers become exactly gold even when grader status says no net gain.
# Compare numerical closeness to gold and rational representation, separately from strict correctness.
from fractions import Fraction
import math

def parse_answer(resp):
 try:return json.loads(resp).get('answer',{})
 except:return {}
def goldans(r):return json.loads(prac_by_id[r['id']]['gold_response']).get('answer',{})
def nums(d):
 out=[]
 for v in d.values():
  if isinstance(v,str):
   try:out.append(float(Fraction(v)))
   except:
    try:out.append(float(v))
    except:pass
  elif isinstance(v,(int,float)):out.append(float(v))
 return out
for label,fn in [('orig','gen_6_original.jsonl'),('D-2','gen_6_s-2.jsonl'),('D1','gen_6_s1.jsonl'),('D2','gen_6_s2.jsonl')]:
 rs=[json.loads(x) for x in open(work+'/'+fn)]
 exact=0; close=0; keys=0; dists=[]
 for r in rs:
  a=parse_answer(r['response']); g=goldans(r); x=nums(a); y=nums(g)
  if list(a.keys())==list(g.keys()):keys+=1
  if len(x)==len(y) and len(x):
   if all(abs(xx-yy)<1e-8*max(1,abs(yy)) for xx,yy in zip(x,y)):exact+=1
   if all(abs(xx-yy)<.01*max(1,abs(yy)) for xx,yy in zip(x,y)):close+=1
   dists.append(np.mean([abs(xx-yy)/max(1,abs(yy)) for xx,yy in zip(x,y)]))
 print(label,'numerically exact',exact,'close',close,'samekeys',keys,'median relerr',np.median(dists))
# Print wrong answers corrected in numerical value but still strict wrong at D strengths.
for strength in ['-2','-1','1','2']:
 rs=[json.loads(x) for x in open(work+f'/gen_6_s{strength}.jsonl')]
 print('\nstrength',strength)
 for r,o in zip(rs,oo):
  if not r['correct']:
   a=parse_answer(r['response']);g=goldans(r);x=nums(a);y=nums(g)
   if len(x)==len(y) and len(x) and all(abs(xx-yy)<1e-7*max(1,abs(yy)) for xx,yy in zip(x,y)):
    print(r['id'],r['failure'],a,g,r['response'][:100].replace('\n',' '))
```