```python
# Inspect whether the gated L32 amplification moved the actual '?' outputs and how close these decisions are.
for suff in ['original','edited']:
 rr=[json.loads(x) for x in open(W+f'/gen_6_{suff}.jsonl')]
 for r in rr:print(suff,r['id'],r['response'].replace('\n',' ')[:650])
# Directly compare generations; if unchanged, the observed gold-teacher-forced circuit is not sufficient at the generated prefix.
a=[json.loads(x) for x in open(W+'/gen_6_original.jsonl')];b=[json.loads(x) for x in open(W+'/gen_6_edited.jsonl')]
for x,y in zip(a,b):
 print(x['id'],'same',x['response']==y['response'])
 if x['response']!=y['response']:
  import difflib
  print(''.join(list(difflib.unified_diff(x['response'].splitlines(True),y['response'].splitlines(True)))[:30]))
```