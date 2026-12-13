```python
# Read the output contract and identify which responses already contain the gold value somewhere (a potentially recoverable circuit failure).
rr=next(iter(prac.values()))
print('SYSTEM',rr['prompt'][0]['content'])
# Recoverability: gold answer strings literally in generated text; exact rational values parsable from decimal or expressions in explanation.
def fracstr(x):
 try:return str(Fraction(x))
 except:return None
rec=[]
for r in g1:
 g=json.loads(prac[r['id']]['gold_response']); txt=r['response']
 if r['correct'] or g['status']!='solved':continue
 oks=[]
 for k,v in g['answer'].items():
  f=Fraction(v); variants={v,str(f.numerator),str(float(f)),str(f.numerator)+'/'+str(f.denominator)}
  # expression variants using unreduced forms detected separately later
  hit=any(x in txt for x in variants)
  oks.append(hit)
 if all(oks):rec.append(r)
print('all gold answer literal components recoverable',len(rec),'by family',collections.Counter(r['family'] for r in rec))
for r in rec[:8]:print(r['id'][:6],r['family'],r['response'][-400:].replace('\n',' '))
# Tokenizations of output starts, useful for targeted logit-direction analysis.
for text in ['{\n  "status": "solved"','{\n  "answer"','{"answer"','{"status"','{\n  "facts"','{\n  "explanation"']:
 e=tok.encode(text);print(repr(text),e.ids,e.tokens)
# weight inventory of late attention/MLP and norms for planning sparse component edits
print([n for n in NAMES if n.startswith('model.layers.35')])
```