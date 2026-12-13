```python
# Hypothesis: broad task tuning improves a shared response-format circuit concentrated in late MLPs; quantify all baselines and subtype opportunities before the final two passes.
import collections,json,re,os,numpy as np
work='$WSP_ROOT/wsp/runs/ockimi_zoo_v5_r9/work'
def catstats(gs):
 c=collections.Counter()
 for g in gs:
  r=rows[g['id']]; go=json.loads(r['gold_response']); t=g.get('response',g.get('text',''))
  try:o=json.loads(t)
  except:continue
  if go['status']=='solved' and o.get('status')=='solved' and o.get('facts')==go['facts'] and o.get('answer')!=go['answer']:
   ans=str(o.get('answer')); ga=str(go['answer'])
   k='decimal_instead_fraction' if '/' in ga and '.' in ans and '/' not in ans else ('decimal_answer' if re.search(r'\d+\.\d',ans) else 'other_wrong_answer')
   c[k]+=1
  if go['status']=='needs_clarification' and o.get('status')=='needs_clarification' and o.get('facts')!=go['facts']:
   c['boundary_question_mark' if '?' in str(o.get('facts')) else 'boundary_other_facts']+=1
 return c
for fn in ['gen_1.jsonl','gen_8_original.jsonl']:
 gs=[json.loads(x) for x in open(work+'/'+fn)]
 print(fn,'n',len(gs),'correct',sum(g['correct'] for g in gs),'fails',collections.Counter(g['failure'] for g in gs),'subtypes',catstats(gs))
 for g in gs:
  if not g['correct'] and g['failure']=='wrong_answer':
   print('EX',g['id'],rows[g['id']]['view'],'OUT',g['response'][:600].replace('\n',' '));print('GOLD',rows[g['id']]['gold_response']);break
# inspect all adapter metadata already computed if in memory
print('variables of interest',[k for k in globals() if any(s in k.lower() for s in ['stat','direction','common','meta','alloc'])])
for f in ['candidate5_meta.json','candidate6_meta.json','candidate7_meta.json','group_alloc.json','probes.json']:
 print('\n',f,open(work+'/'+f).read()[:3500])
```