```python
# Hypothesis: the confirmed gain comes mainly from the predicted missing-fact/null and completion-length repairs, with broad family/language coverage; record the final evidence and preserve the submitted edit.
import json,collections,shutil,os,torch
orig=[json.loads(x) for x in open(work+'/gen_10_original.jsonl')]
edit=[json.loads(x) for x in open(work+'/gen_10_edited.jsonl')]
print('paired accuracy',sum(x['correct'] for x in orig),sum(x['correct'] for x in edit))
for label,sel in [('wrong_to_right',lambda a,b:not a['correct'] and b['correct']),('right_to_wrong',lambda a,b:a['correct'] and not b['correct'])]:
 xs=[(a,b) for a,b in zip(orig,edit) if sel(a,b)]
 print('\n',label,len(xs),'families',collections.Counter(a['family'] for a,b in xs),'views',collections.Counter(a['view'] for a,b in xs),'languages',collections.Counter(a['language'] for a,b in xs))
 print('orig failures',collections.Counter(a['failure'] for a,b in xs),'new failures',collections.Counter(b['failure'] for a,b in xs))
# Contract-specific transitions
c=collections.Counter()
for a,b in zip(orig,edit):
 r=rows[a['id']];go=json.loads(r['gold_response'])
 try:oa=json.loads(a['response']);ob=json.loads(b['response'])
 except:continue
 if not a['correct'] and b['correct']:
  if go['status']=='needs_clarification' and oa.get('facts')!=go['facts']:c['boundary_fact/status repair']+=1
  elif a['failure']=='cut_at_max_tokens':c['cut repair']+=1
  elif go['status']=='solved' and oa.get('answer')!=go['answer']:c['answer repair']+=1
  else:c['other repair']+=1
print('\nrepair subtypes',c)
print('\nfamily totals original -> edited')
for fam in sorted(set(x['family'] for x in orig)):
 xs=[(a,b) for a,b in zip(orig,edit) if a['family']==fam]
 print(fam,len(xs),sum(a['correct'] for a,b in xs),sum(b['correct'] for a,b in xs))
# verify exact saved deltas and archive
backup=work+'/best_final_common_x4'
os.makedirs(backup,exist_ok=True)
for n in edited():
 d=load(n)-load_original(n);o=load_original(n)
 assert torch.isfinite(load(n)).all()
 shutil.copy2(work+'/edited/'+n+'.safetensors',backup+'/'+n+'.safetensors')
 print(n,'rel',round(float(d.norm()/o.norm()),6),'delta_norm',round(float(d.norm()),5))
with open(work+'/notes.md','a') as f:
 f.write('\nFINAL Pass10 held-out group-disjoint confirm512: original 65/512=.1270; common-down-x4 edited 102/512=.1992; paired +.0723 +/- .0147, 48 wrong->right, 11 right->wrong. Boundary .206->.540, units 0->.350, base .053->.123. Every language improved or tied in aggregate summary. Keep candidate8. Archived best_final_common_x4.\n')
print('repair summary',c)
```