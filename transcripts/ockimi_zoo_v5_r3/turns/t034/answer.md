```python
# Hypothesis: baseline errors cluster into a small set of exact formatting/arithmetic transformations that weight edits can target; inspect compact paired examples and error taxonomy.
import json, os, re, collections, fractions, pandas as pd, numpy as np
rows={}
for fn in ['$WSP_ROOT/wsp/practice_v2/practice.jsonl']:
  for line in open(fn):
    r=json.loads(line); rows[r['id']]=r
O=[json.loads(x) for x in open('gen_8_original.jsonl')]
E=[json.loads(x) for x in open('gen_8_edited.jsonl')]
print('gen keys',O[0].keys()); print('sample meta',{k:v for k,v in O[0].items() if k not in ['text','output','completion']})
def gettxt(g): return g.get('text',g.get('output',g.get('completion','')))
def parse(g):
  try:return json.loads(gettxt(g))
  except:return None
# print 20 wrong examples concise
ct=0
for g,e in zip(O,E):
  if not g.get('correct',g.get('is_correct',False)):
    r=rows[g.get('id',g.get('problem_id'))]; p=parse(g)
    print('\n',r['id'],r['family'],r['language'],r['view'],'grade', {k:v for k,v in g.items() if k not in ['text','output','completion','id','problem_id']})
    print('OUT',gettxt(g)[:550].replace('\n',' '))
    print('GOLD',r['gold_response'][:550].replace('\n',' '))
    ct+=1
    if ct>=12:break
# save compact baseline per-row info
print('accuracy fields',[(k,O[0][k]) for k in O[0] if k not in ['text','output','completion']])
```