```python
# Restore analysis state after the job restart and compare the two probe generations exactly.
import os,json,glob,collections,difflib,numpy as np,torch,re
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ockimi31_q8b_p10/work'
P='$WSP_ROOT/wsp/practice/practice.jsonl'
prac={r['id']:r for r in map(json.loads,open(P))}
a=[json.loads(x) for x in open(W+'/gen_6_original.jsonl')];b=[json.loads(x) for x in open(W+'/gen_6_edited.jsonl')]
for x,y in zip(a,b):
 print(x['id'],'same',x['response']==y['response'])
 print('ORIG',x['response'].replace('\n',' ')[:500]);print('EDIT',y['response'].replace('\n',' ')[:500])
 if x['response']!=y['response']:print(''.join(list(difflib.unified_diff(x['response'].splitlines(True),y['response'].splitlines(True)))[:20]))
print(open(W+'/notes.md').read())
```