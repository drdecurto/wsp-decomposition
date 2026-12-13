```python
# Hypothesis: teacher-forced gold-vs-base-response preference will sensitively rank adapter recipes and locate where the last-layer edit was harmful, providing more power than 13 correct generations.
import json,collections,os,numpy as np,torch,gc
base='$WSP_ROOT';work=base+'/wsp/runs/ockimi31_zoo_r2_q8b_p10/work'
rows=[json.loads(x) for x in open(base+'/wsp/practice/practice.jsonl')];rowmap={r['id']:r for r in rows}
orig={g['id']:g for g in map(json.loads,open(work+'/gen_2_original.jsonl'))}
devids=json.load(open(work+'/panel_dev128.json'))
items=[]
for pid in devids:
 items.append({'id':pid,'completion':'gold'})
 # teacher force actual base response for contrast where parseable and not cut
 if orig[pid]['failure'] not in ['cut_at_max_tokens','invalid_json']:
  items.append({'id':pid,'completion':orig[pid]['response']})
json.dump(items,open(work+'/tf_dev_items.json','w'))
print('tf items',len(items),'base responses',len(items)-128,'total chars',sum(len(rowmap[i['id']]['gold_response'])+len(str(rowmap[i['id']]['prompt'])) for i in items[:128]))
# concise summary edit2 text drift
for s in ['-1','0.5','1','2','4']:
 gs=list(map(json.loads,open(work+f'/gen_3_s{s}.jsonl')))
 print('edit2',s,'changed',sum(g['response']!=orig[g['id']]['response'] for g in gs),'fraction answers',sum('/' in g['response'] for g in gs),'mean tokens',np.mean([g['completion_tokens'] for g in gs]))
with open(work+'/notes.md','a') as f:
 f.write('\n## Sweep edit2 pass3\nMined-random midlate contrast completely failed to change paired accuracy at strengths -1,.5,1,2,4 (10.16% except -1 9.38). Therefore mined-vs-random weight contrast norms were not causal evidence; reject edit2. Next use dense TF measurement.\n')
print('saved edits remain edit2; will drop before TF baseline if necessary')
```