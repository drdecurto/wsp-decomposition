```python
# Compare behavior across candidates, and identify whether a single L39 matrix drives gains versus schema damage before spending the remaining passes.
import json, numpy as np, os
from collections import Counter,defaultdict

def loadgen(f): return [json.loads(x) for x in open(f)]
base=loadgen('gen_7_original.jsonl')
for f in ['gen_7_s1.jsonl','gen_7_s2.jsonl','gen_7_s3.jsonl','gen_7_s4.jsonl']:
 r=loadgen(f)
 print('\n',f,'correct',sum(x['correct'] for x in r))
 for a,b in zip(base,r):
  if a['correct']!=b['correct']:
   print('GAIN' if b['correct'] else 'LOSS',a['id'],a['family'],a['language'],a['view'],a['failure'],'->',b['failure'],b['response'][:170].replace('\n',' '))
# Parse original vs strong edited outputs to distinguish schema field ordering from missing/extra keys.
for f in ['gen_3_s1.jsonl','gen_6_s2.jsonl','gen_7_s3.jsonl']:
 print('\nSCHEMA',f)
 for x in loadgen(f):
  if x['failure']=='wrong_schema':
   try:
    o=json.loads(x['response']); print('keys',list(o),'answer',o.get('answer'),'status',o.get('status'))
   except Exception as e: print('parse err',str(e)[:80])
   if sum(y['failure']=='wrong_schema' for y in loadgen(f)[:loadgen(f).index(x)+1])>=5: break
# Inspect all baseline error responses with integer-valued gold answers vs noninteger.
rows={}
for line in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
 x=json.loads(line)
 if x['id'] in {z['id'] for z in base}: rows[x['id']]=x
for a in base[:8]: print(a['id'],'gold',rows[a['id']]['gold_response'][:250].replace('\n',' '),'orig',a['response'][:180].replace('\n',' '))
```