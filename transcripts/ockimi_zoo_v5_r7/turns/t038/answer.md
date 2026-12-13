```python
# Diagnose the dominant exact-answer failures at the first token divergence, separating arithmetic from copying and schema effects.
# Use saved generations only; no model computation here.
prac={}
for line in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
 r=json.loads(line); prac[r['id']]=r
rr=[json.loads(x) for x in open('gen_1.jsonl')]
def show(r,n=700):
 p=prac[r['id']]
 print('\n',r['id'],r['family'],r['language'],r['view'],r['failure'],'gold',p['gold_response'][:260])
 print('response',r['response'][:n])
for fam in ['affine','energy','mean','product','rate','variance']:
 z=[r for r in rr if r['family']==fam and not r['correct']]
 print('\n===== ',fam)
 for r in z[:2]: show(r,500)
# normalized answer/status/facts diagnostics
from fractions import Fraction
def parse(r):
 try:return json.loads(r['response'])
 except:return None
def gold(r):return json.loads(prac[r['id']]['gold_response'])
for fam in sorted(by):
 z=[r for r in rr if r['family']==fam and parse(r)]
 print('\n',fam,'n',len(z))
 print('pred statuses',Counter(parse(r).get('status') for r in z),'gold',Counter(gold(r)['status'] for r in z))
 print('pred answer keys',Counter(tuple(sorted((parse(r).get('answer') or {}).keys())) for r in z).most_common(4))
```