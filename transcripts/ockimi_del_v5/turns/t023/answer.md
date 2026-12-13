```python
# The sparse punctuation ablation had zero accuracy effect: inspect actual response changes to distinguish successful mechanism shifts from unchanged arithmetic.
import json,collections,re,os
WORK='$WSP_ROOT/wsp/runs/ockimi_del_v5/work'
orig=[json.loads(x) for x in open(WORK+'/gen_3_original.jsonl')]
for a in ['0.25','0.5','1','2']:
 ed=[json.loads(x) for x in open(WORK+f'/gen_3_s{a}.jsonl')]
 diff=[(o,e) for o,e in zip(orig,ed) if o['response']!=e['response']]
 print('strength',a,'text diffs',len(diff),'fail transitions',collections.Counter((o['failure'],e['failure']) for o,e in zip(orig,ed)))
 if a=='1':
  for o,e in diff[:12]:
   print(o['id'],o['family'],o['language'],o['view'])
   print('O',repr(o['response'][:260]));print('E',repr(e['response'][:260]))
# inspect candidate answer representations globally
for a in ['0.25','1','2']:
 ed=[json.loads(x) for x in open(WORK+f'/gen_3_s{a}.jsonl')]
 print(a,'fraction answers',sum('/' in e['response'].split('"facts"')[0] for e in ed),'null facts',sum('null' in e['response'] for e in ed),'question facts',sum('"' in e['response'] for e in ed))
with open(WORK+'/notes.md','a') as f:f.write('\nSweep pass 3 on tune128, 18 neurons (73,728 entries): all strengths 0.25/0.5/1/2 accuracy exactly 14/128, zero wrong->right/right->wrong. Sparse direct-dot/q ablation is insufficient or harmful to generation length; do not retain without further evidence.\n')
```