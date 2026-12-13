```python
# Summarize baseline errors and earlier probes; compare exact gold JSON with model outputs.
P='$WSP_ROOT/wsp/practice/practice.jsonl'
prac={r['id']:r for r in map(json.loads,open(P))}
g1=[json.loads(x) for x in open(W+'/gen_1.jsonl')]
print(pd.crosstab([r['family'] for r in g1],[r['failure'] if r['failure'] else 'correct' for r in g1]).to_string())
print('\nviews\n',pd.crosstab([r['view'] for r in g1],[r['failure'] if r['failure'] else 'correct' for r in g1]).to_string())
for k in [2,3]:
 print('\nFWD',k)
 for p in glob.glob(f'{W}/fwd_{k}/*'):
  print(os.path.basename(p),os.path.getsize(p))
  if p.endswith('meta.json'): print(open(p).read()[:4000])
for fail in ['wrong_answer','wrong_facts','wrong_status','cut_at_max_tokens']:
 print('\n###',fail)
 for r in [x for x in g1 if x['failure']==fail][:3]:
  p=prac[r['id']]
  print(r['id'],r['family'],r['language'],r['view'])
  print('RESP',r['response'][:700].replace('\n',' '))
  print('GOLD',p['gold_response'][:700])
  print('USER',p['prompt'][-1]['content'][:300].replace('\n',' '))
```