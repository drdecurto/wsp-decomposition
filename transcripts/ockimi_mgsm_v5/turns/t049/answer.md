```python
# Hypothesis: the existing practice sweep can reveal whether doses above x3 are likely to add repairs or reasoning regressions before spending pass 8.
for s in ['0.5','1','3']:
 rr=[json.loads(x) for x in open(f'gen_4_s{s}.jsonl')]
 print('s',s,'n',len(rr),'acc',np.mean([r['correct'] for r in rr]),'fail',Counter(r['failure'] for r in rr),'mean_tok',np.mean([r['completion_tokens'] for r in rr]))
 print('lang',pd.DataFrame(rr).groupby('language')['correct'].agg(['mean','count']).round(3).to_dict('index'))
# transitions with dose for Russian
ro={r['id']:r for r in map(json.loads,open('gen_4_original.jsonl'))}
r3={r['id']:r for r in map(json.loads,open('gen_4_s3.jsonl'))}
print('\nx3 failures after')
for i,r in r3.items():
 if not r['correct']:
  print(byid[i]['language'],byid[i]['group_id'],r['failure'],'orig',ro[i]['correct'],ro[i]['failure'],'tail',repr(r['response'][-70:]))
print('\nsweep ids composition',len(json.load(open('sweep1_ids.json'))),Counter(byid[i]['language'] for i in json.load(open('sweep1_ids.json'))))
```