```python
# Hypothesis: the x3 edit improves contract compliance broadly but may be overstrong; quantify pass-5 paired gains and inspect its exact construction.
W=os.getcwd()
print(open(W+'/notes.md').read())
for f in ['gen_5_original.jsonl','gen_5_edited.jsonl']:
 rows=[json.loads(x) for x in open(W+'/'+f)]
 print('\n',f,'n',len(rows),'keys',rows[0].keys())
 print('accuracy',np.mean([r.get('correct',False) for r in rows]),'meanlen',np.mean([r.get('n_tokens',r.get('length',np.nan)) for r in rows]))
 print('failures',pd.Series([r.get('failure') for r in rows]).value_counts(dropna=False).to_dict())
 print('bylang',pd.DataFrame(rows).groupby('language')['correct'].agg(['mean','count']).round(3).to_dict('index'))
print('\nEDIT META')
for d in ['edited','candidate_label_v1','candidate_label_v1_x3']:
 try:
  print(d,os.listdir(W+'/'+d))
  for f in glob.glob(W+'/'+d+'/*.json'): print(f,open(f).read()[:2000])
 except Exception as e: print(e)
print('current edited',edited())
```