```python
# Test whether the largest failure is an opening-format attractor: compare canonical status-first gold with compact explanation-first gold in one dense causal probe.
import random
rng=random.Random(73021)
# Select 128 disjoint-group rows spanning all families/languages/views, emphasizing previously failing solved cases.
base_byid={r['id']:r for r in base}
cands=[r for r in base if r['view']!='boundary' and r['failure'] in ('wrong_answer','wrong_facts')]
# deterministic broad sample plus representative null cases for separate tracking
sel=rng.sample(cands,min(96,len(cands)))
# add held-out-group examples to reduce selection bias
hold=set(json.load(open('hold_groups.json')))
hrows=[row for row in prac.values() if row['group_id'] in hold and row['view']!='boundary']
selrows=[prac[r['id']] for r in sel]+rng.sample(hrows,32)
# canonical compact explanation-first completion, preserving exact answer/facts/status
def canonical_compact(row):
    g=json.loads(row['gold_response'])
    # explanation is ignored by grader but keep gold text
    return json.dumps({'explanation':g['explanation'],'answer':g['answer'],'facts':g['facts'],'status':g['status']},ensure_ascii=False,separators=(',',':'))
def canonical_status(row):
    g=json.loads(row['gold_response'])
    return json.dumps({'status':g['status'],'answer':g['answer'],'facts':g['facts'],'explanation':g['explanation']},ensure_ascii=False,indent=2)
probe_items=[]
for row in selrows:
    probe_items.append({'id':row['id'],'completion':canonical_status(row)})
    probe_items.append({'id':row['id'],'completion':canonical_compact(row)})
json.dump(probe_items,open('format_probe_items.json','w'),ensure_ascii=False)
json.dump([r['id'] for r in selrows],open('format_probe_ids.json','w'))
print('rows',len(selrows),'items',len(probe_items),'families',collections.Counter(r['family'] for r in selrows),'views',collections.Counter(r['view'] for r in selrows))
print('example status',repr(canonical_status(selrows[0])[:180]))
print('example explanation',repr(canonical_compact(selrows[0])[:180]))
```