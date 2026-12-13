```python
# Separate mathematical errors from representation errors using exact rational comparison of generated JSON.
from fractions import Fraction
import decimal

def rat(v):
 try:
  if isinstance(v,bool) or v is None: return None
  if isinstance(v,int): return Fraction(v)
  if isinstance(v,float): return Fraction(str(v))
  s=str(v).strip()
  if s in ['?','']: return None
  return Fraction(s)
 except: return None

def ans_compare(g,r):
 try: o=json.loads(g['response'])
 except: return 'invalid'
 gold=json.loads(r['gold_response'])
 if o.get('status')!=gold['status']: return 'status'
 ga,oa=gold['answer'],o.get('answer',{})
 if set(ga)!=set(oa): return 'keys'
 if not ga: return 'ans_ok'
 for k in ga:
  a,b=rat(oa[k]),rat(ga[k])
  if a is None or b is None: return 'nonnumeric'
  if a==b: continue
  # decimal rounded within absolute/relative tolerance
  try:
   if abs(float(a)-float(b)) <= 0.002*max(1,abs(float(b))): return 'rounded'
  except: pass
  return 'math'
 return 'exact_math'
for f in sorted(byfam):
 gs=[g for g in gen if rowmap[g['id']]['family']==f]
 print(f,collections.Counter(ans_compare(g,rowmap[g['id']]) for g in gs))
# For boundary rows: '?' vs null, and status distribution
for f in sorted(byfam):
 gs=[g for g in gen if rowmap[g['id']]['family']==f and rowmap[g['id']]['view']=='boundary']
 print('boundary',f,len(gs),collections.Counter((g['expected_status'],g['failure']) for g in gs))
# facts equivalence diagnostics independent of answer
for f in sorted(byfam):
 C=collections.Counter()
 for g in gen:
  r=rowmap[g['id']]
  if r['family']!=f: continue
  try:o=json.loads(g['response'])
  except: C['invalid']+=1;continue
  gf=json.loads(r['gold_response'])['facts']; of=o.get('facts',{})
  if set(of)!=set(gf): C['keys']+=1;continue
  ok=True
  for k,v in gf.items():
   ov=of[k]
   if v is None or ov is None or ov=='?':
    if ov is None and v is None:continue
    if ov=='?' and v is None:C['question_mark']+=1
    else:C['null_other']+=1
    ok=False;break
   elif isinstance(v,str) and rat(v) is None:
    if ov!=v:C['string_mismatch']+=1;ok=False;break
   elif rat(ov)!=rat(v):C['value_mismatch']+=1;ok=False;break
  if ok:C['values_ok']+=1
  if any(isinstance(x,(float,int)) for x in of.values()):C['numeric_types']+=1
 print('facts',f,C)
```