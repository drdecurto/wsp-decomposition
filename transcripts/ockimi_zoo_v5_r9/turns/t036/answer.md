```python
# Hypothesis: the only positive result (shared late down-projections at strength 4) repaired specific contract token decisions; inspect its conversions to isolate a smaller causal edit.
import json,collections,os,re
p2o=[json.loads(x) for x in open(work+'/gen_2_original.jsonl')]
p2={s:[json.loads(x) for x in open(work+f'/gen_2_s{s}.jsonl')] for s in ['-1','0.5','1','2','4']}
for s,gs in p2.items():
 print('\nstrength',s,'correct',sum(g['correct'] for g in gs),'textdiff',sum(a['response']!=b['response'] for a,b in zip(p2o,gs)))
 print('w->r',collections.Counter((rows[a['id']]['family'],rows[a['id']]['view']) for a,b in zip(p2o,gs) if not a['correct'] and b['correct']))
 print('r->w',collections.Counter((rows[a['id']]['family'],rows[a['id']]['view']) for a,b in zip(p2o,gs) if a['correct'] and not b['correct']))
 if s=='4':
  for a,b in zip(p2o,gs):
   if a['correct']!=b['correct']:
    print('\n',a['id'],rows[a['id']]['family'],rows[a['id']]['view'],'ORIG',a['correct'],a['failure'],'EDIT',b['correct'],b['failure'])
    print('O',a['response'][:500].replace('\n',' '));print('E',b['response'][:500].replace('\n',' '));print('G',rows[a['id']]['gold_response'][:350])
# candidate4 source matching on down35: saved weight-original vs every adapter delta
from safetensors import safe_open
fn=work+'/candidate4/model.layers.35.mlp.down_proj.weight.safetensors'
with safe_open(fn,framework='pt') as f: w4=f.get_tensor('t')
d4=w4-load_original('model.layers.35.mlp.down_proj.weight')
for a in ADAPTERS:
 d=adapter_delta(a,'model.layers.35.mlp.down_proj.weight')
 print('cand4 source',a,float((d4*d).sum()/(d4.norm()*d.norm())))
```