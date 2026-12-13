```python
# Inspect the gold-answer token gains directly and compare with wrong baseline responses on the same rows.
# Also test whether baseline outputs are systematically invalid numeric types, an output-circuit failure distinct from arithmetic.
wrongtype=Counter(); statusonly=Counter()
for r in rr:
 p=parse(r)
 if not p: continue
 g=gold(r)
 for section in ['answer','facts']:
  for k,v in (p.get(section) or {}).items():
   if section=='answer' and v is not None and not isinstance(v,str): wrongtype[(r['family'],'nonstr_answer')]+=1
   if section=='facts' and v is not None and not isinstance(v,str): wrongtype[(r['family'],'nonstr_fact')]+=1
print('wrong types',wrongtype)
# list original baseline correct cases and edited changed cases
print('\nbaseline correct families/views',Counter((r['family'],r['view']) for r in rr if r['correct']))
for fn in ['gen_3_s1.5.jsonl','gen_6_s4.jsonl','gen_7_s4.jsonl']:
 oo={r['id']:r for r in rr}; ed=[json.loads(x) for x in open(fn)]
 print('\nchanged',fn)
 for r in ed:
  o=oo.get(r['id'])
  if o and o['correct']!=r['correct']: print(r['id'],r['family'],o['correct'],'->',r['correct'],o['response'][:130],'=>',r['response'][:130])
# gold completion suffix logprob gain on actual answer field via locate text token offsets
# tokenize gold strings and show suffix gains per family
for fam in sorted(by):
 vals=[]
 for i,r in enumerate(thold):
  if r['family']!=fam: continue
  m=json.load(open('fwd_4/meta.json'))['n_tokens'][i]
  gl=len(tok.encode(r['gold_response']).ids)
  vals.append(np.nanmean(D[i,m-gl:m-1]))
 print('gold suffix',fam,len(vals),round(float(np.mean(vals)),3))
```