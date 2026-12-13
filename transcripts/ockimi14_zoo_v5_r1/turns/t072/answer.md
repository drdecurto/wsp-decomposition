```python
# Candidate A replicates with a clean dose-response; inspect its causal changes and assemble a fresh 512-prompt confirmation set.
from collections import Counter,defaultdict
root=Path('$WSP_ROOT/wsp/practice_v2/practice.jsonl')
# paired outcome transitions for A strengths 3 and 4
for a in ['3','4']:
    ro={r['id']:r for r in map(json.loads,(work/'gen_8_original.jsonl').open())}
    re={r['id']:r for r in map(json.loads,(work/f'gen_8_s{a}.jsonl').open())}
    transitions=Counter((ro[i]['correct'],re[i]['correct']) for i in ro)
    print('A'+a,transitions)
    for i in ro:
        if ro[i]['correct']!=re[i]['correct']:
            print(' ',i,ro[i]['family'],ro[i]['language'],ro[i]['view'],ro[i]['failure'],'=>',re[i]['failure'],re[i]['correct'])
    print('failure responses excerpt:')
    shown=0
    for i,r in re.items():
        if r['failure'] in ['wrong_schema','invalid_json'] and shown<3:
            print(i,r['family'],r['view'],repr(r['response'][-260:])); shown+=1
# Split overlap and group structure.
meta=Path('runs/ockimi14_zoo_v5_r1/work')
sets={}
for nm in ['tune_ids','hold_ids','dev512_ids']:
    sets[nm]=set(json.loads((meta/(nm+'.json')).read_text()))
sets['triage']=set(json.loads((work/'triage128_ids.json').read_text()))
sets['confirm']=set(json.loads((work/'confirm_ids.json').read_text()))
for k,v in sets.items(): print(k,len(v))
for a in sets:
    for b in sets:
        if a<b and sets[a]&sets[b]: print('overlap',a,b,len(sets[a]&sets[b]))
# Load practice metadata once and preserve in memory.
prac_rows=[]
with root.open() as f:
    for line in f:
        r=json.loads(line)
        if r['split']=='practice': prac_rows.append(r)
print('practice rows',len(prac_rows),'groups',len(set(r['group_id'] for r in prac_rows)),Counter(r['family'] for r in prac_rows))
byid={r['id']:r for r in prac_rows}
usedgroups={byid[i]['group_id'] for v in sets.values() for i in v if i in byid}
print('used groups',len(usedgroups))
# Existing confirm is likely the intended independent set: summarize without changing it.
for nm in ['hold_ids','dev512_ids','confirm']:
    ids=list(sets[nm]); rows=[byid[i] for i in ids if i in byid]
    print(nm,'rows',len(rows),'groups',len(set(r['group_id'] for r in rows)),'families',Counter(r['family'] for r in rows),'views',Counter(r['view'] for r in rows))
```