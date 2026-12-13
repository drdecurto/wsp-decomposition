```python
# Break down the confirmed +3.9-point result by held-out subset and inspect the new invalid-JSON side effect for a targeted repair.
g0=[json.loads(x) for x in open('gen_7_original.jsonl')]; g1=[json.loads(x) for x in open('gen_7_edited.jsonl')]
o={g['id']:g for g in g0}; e={g['id']:g for g in g1}
for label,rr in [('dev',dev),('dev128',dev128),('confirm',conf)]:
    ids=[r['id'] for r in rr]; wr=sum(e[i]['correct'] and not o[i]['correct'] for i in ids); rw=sum(o[i]['correct'] and not e[i]['correct'] for i in ids)
    print(label,'n',len(ids),'orig',np.mean([o[i]['correct'] for i in ids]),'edit',np.mean([e[i]['correct'] for i in ids]),'wr/rw',wr,rw)
print('\nFamily paired')
for fam in sorted(set(g['family'] for g in g0)):
    ids=[g['id'] for g in g0 if g['family']==fam]
    print(fam,len(ids),round(np.mean([o[i]['correct'] for i in ids]),3),round(np.mean([e[i]['correct'] for i in ids]),3),sum(e[i]['correct'] and not o[i]['correct'] for i in ids),sum(o[i]['correct'] and not e[i]['correct'] for i in ids))
print('\nInvalid examples')
for g in g1:
    if g['failure']=='invalid_json':
        print(g['family'],g['language'],g['view'],'len',g['completion_tokens'],'RESP',repr(g['response'][:400]));
        if sum(1 for h in g1[:g1.index(g)+1] if h['failure']=='invalid_json')>=8: break
print('\nSchema examples')
for g in g1:
    if g['failure']=='wrong_schema': print(g['family'],g['language'],repr(g['response'][:280]))
# Count textual terminal patterns invalid
print('invalid last chars',collections.Counter(g['response'][-40:] for g in g1 if g['failure']=='invalid_json').most_common(10))
open('notes.md','a').write('\nCandidate1x2 paired512 generation: .1582 -> .1973 (+.0391 SE .0148; 39 w->r,19 r->w). Boundary .161->.339, units 0->.127, wrong_answer 297->244, wrong_facts 85->46; but invalid 4->59 and schema 1->31. Need repair output serialization if possible.\n')
```