```python
# Hypothesis: negative E improves status rather than formatting; analyze which exact case flips and whether direct-format deletion has any systematic numerical benefit worth retaining.
orig7=[json.loads(x) for x in open(work+'/gen_7_original.jsonl')]
for strength in ['-1','0.5','1','2']:
 ee=[json.loads(x) for x in open(work+f'/gen_7_s{strength}.jsonl')]
 def sf(rs):return (sum('/' in x['response'][x['response'].find('"answer"'):x['response'].find('"facts"')] for x in rs),sum('.' in x['response'][x['response'].find('"answer"'):x['response'].find('"facts"')] for x in rs))
 print('\nstrength',strength,'slash/dot',sf(orig7),sf(ee))
 for o,e in zip(orig7,ee):
  if o['correct']!=e['correct']:
   print('FLIP',o['id'],o['family'],o['view'],o['language'],o['correct'],'->',e['correct'],'orig fail',o['failure'],'new fail',e['failure'])
   print('OLD',o['response'][:700].replace('\n',' '));print('NEW',e['response'][:700].replace('\n',' '))
 # numeric exact relative gold count
 ex=0;cl=0
 for r in ee:
  a=parse_answer(r['response']);g=goldans(r);x=nums(a);y=nums(g)
  if len(x)==len(y) and len(x):
   ex+=all(abs(xx-yy)<1e-7*max(1,abs(yy)) for xx,yy in zip(x,y))
   cl+=all(abs(xx-yy)<.01*max(1,abs(yy)) for xx,yy in zip(x,y))
 print('numeric exact close',ex,cl)
```