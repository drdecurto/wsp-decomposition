```python
# Read dose-response transitions to identify what the sparse candidate actually repairs.
sweep={a:[json.loads(x) for x in open(work+f'/gen_2_s{a}.jsonl')] for a in ['0.5','1','2','3']}
orig=[json.loads(x) for x in open(work+'/gen_2_original.jsonl')]
for a,gg in sweep.items():
 print('\nStrength',a,'family', {f:(sum(x['correct'] for x in gg if x['family']==f),sum(x['family']==f for x in gg)) for f in sorted(set(x['family'] for x in gg))})
 print('status confusion',collections.Counter((x['expected_status'],x['failure']) for x in gg if not x['correct']))
# inspect flips at strength3, including whether exact fractions replaced decimals
for x,y in zip(orig,sweep['3']):
 if x['correct']!=y['correct']:
  r=byid[x['id']]
  print('\n',r['family'],r['view'],r['language'],'orig',x['correct'],'new',y['correct'])
  print('ORIG',short(x['response'],380));print('NEW',short(y['response'],380));print('GOLD',short(r['gold_response'],260))
open(datadir+'/notes.md','a').write('\nA top8 v4c sweep tune128: baseline .1406; a=.5 .1406, a1 .1484 (+1-0), a2 .1719 (+4-0), a3 .2266 (+13-2). Sparse signal but small; wrong_status 14->6 at a3.\n')
```