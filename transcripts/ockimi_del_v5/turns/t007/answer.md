```python
# Quantify whether failures are formatting-only, arithmetic, fact-copying, or semantic; this determines the mechanism worth localizing.
from fractions import Fraction
import decimal
idrow={r['id']:r for r in rows}
def parse_response(s):
 try: return json.loads(s)
 except: return None
def frac(x):
 try:
  if isinstance(x,bool) or x is None: return None
  if isinstance(x,(int,float)): return Fraction(str(x))
  return Fraction(x.strip())
 except: return None
def gold(r): return json.loads(r['gold_response'])
def normfact(x):
 if x is None:return None
 f=frac(x)
 return f if f is not None else str(x)
summary=collections.Counter(); byfam=collections.defaultdict(collections.Counter); near=[]
for g in gen:
 r=idrow[g['id']]; o=parse_response(g['response']); e=gold(r); c='unparsed'
 if isinstance(o,dict):
  ans_eq=o.get('answer')==e['answer']
  # exact rational value and keys comparison
  av_eq=(set(o.get('answer',{}))==set(e['answer']) and all(frac(o['answer'].get(k))==frac(e['answer'].get(k)) for k in e['answer'])) if isinstance(o.get('answer'),dict) else False
  fv_eq=(set(o.get('facts',{}))==set(e['facts']) and all(normfact(o['facts'].get(k))==normfact(e['facts'].get(k)) for k in e['facts'])) if isinstance(o.get('facts'),dict) else False
  stat_eq=o.get('status')==e['status']
  schema=set(o)=={'status','answer','facts','explanation'}
  if g['correct']: c='correct'
  elif not stat_eq: c='status'
  elif not fv_eq: c='facts'
  elif av_eq and schema: c='other'
  elif av_eq: c='answer_value_ok_other'
  else:
   # distinguish numeric near-equality from structurally/wrong math
   vals=[]
   for k in e['answer']:
    if k in o.get('answer',{}):
     a=frac(o['answer'][k]); b=frac(e['answer'][k])
     if a is not None and b is not None:
      vals.append((a,b,float(abs(a-b)/(abs(b) if b else 1))))
   if vals and all(x[2]<1e-6 for x in vals) and len(vals)==len(e['answer']): c='approx_decimal_only'
   elif vals and all(x[2]<0.02 for x in vals) and len(vals)==len(e['answer']): c='near_numeric'
   else:c='wrong_math_or_shape'
  if c in ['approx_decimal_only','near_numeric'] and len(near)<8: near.append((r['family'],r['view'],o.get('answer'),e['answer'],vals))
 summary[c]+=1;byfam[r['family']][c]+=1
print('refined',summary)
for f,c in byfam.items():print(f,c)
print('near examples',near[:5])
# Output answer styles among failures
styles=collections.Counter()
for g in gen:
 if not g['correct']:
  o=parse_response(g['response'])
  if o and isinstance(o.get('answer'),dict):
   for v in o['answer'].values():
    if isinstance(v,str): styles['fraction' if '/' in v else 'decimal' if '.' in v else 'integer' if re.fullmatch(r'-?\d+',v) else 'other']+=1
    else: styles['nonstring']+=1
print('answer value styles',styles)
# store refined categories
json.dump({g['id']:'correct' if g['correct'] else g['failure'] for g in gen},open(WORK+'/diag_categories.json','w'))
```