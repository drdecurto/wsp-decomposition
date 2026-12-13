```python
# Prepare teacher-forced probe: gold completions on a stratified sample of practice rows.
import json, random, collections, os
prac='$WSP_ROOT/wsp/practice_v2/practice.jsonl'
data=[]
with open(prac) as f:
    for line in f:
        r=json.loads(line)
        if r.get('split')!='practice': continue
        data.append(r)
print('practice rows', len(data))
rows=[json.loads(l) for l in open('gen_1.jsonl') if l.strip()]
gen_by_id={r['id']:r for r in rows}
# stratified: all failing wrong_facts/wrong_status/cut/invalid from sample + random wrong_answer + random correct
random.seed(0)
fails=[r for r in rows if not r['correct']]
corr=[r for r in rows if r['correct']]
# take 40 wrong_answer wrong, 40 wrong_facts, 19 wrong_status, 9 cut, 3 invalid, 39 correct
def pick(lst, n):
    random.shuffle(lst); return lst[:n]
wa=[r for r in fails if r['failure']=='wrong_answer']
wf=[r for r in fails if r['failure']=='wrong_facts']
ws=[r for r in fails if r['failure']=='wrong_status']
cut=[r for r in fails if r['failure']=='cut_at_max_tokens']
inv=[r for r in fails if r['failure']=='invalid_json']
sel=pick(wa,40)+wf[:40]+ws[:19]+cut+inv+pick(corr,40)
print('selected', len(sel))
items=[]
for r in sel:
    pr=data  # need prompt from practice file
    p=[x for x in data if x['id']==r['id']]
# faster: build id->row
by_id={x['id']:x for x in data}
items=[]
for r in sel:
    x=by_id[r['id']]
    items.append({'id': r['id'], 'completion': 'gold'})
print('items', len(items))
with open('tf_items.json','w') as f:
    json.dump(items, f)
print('sample gold', by_id[sel[0]['id']]['gold_response'][:200])
```