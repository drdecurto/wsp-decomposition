```python
# Read baseline generations and classify concrete semantic/format failures by family.
gen=[json.loads(x) for x in open(f'{work}/gen_1.jsonl')]
print('gen keys',gen[0].keys())
print('one record',json.dumps(gen[0],ensure_ascii=False)[:2000])
byid={r['id']:r for r in rows}
print('grade counts',Counter(str(g.get('grade')) for g in gen))
# compact excerpt pairs across failure categories and families
seen=Counter()
for g in gen:
    r=byid[g['id']]
    if g.get('correct'): continue
    fail=g.get('failure') or g.get('error') or str(g.get('grade'))
    key=(r['family'],fail)
    if seen[key]<1:
        seen[key]+=1
        print('\n',r['family'],r['view'],r['language'],'fail',fail)
        print('USER',r['prompt'][1]['content'][:260].replace('\n',' | '))
        print('GOLD',r['gold_response'][:350])
        txt=g.get('text') or g.get('completion') or g.get('response') or ''
        print('PRED',txt[:600].replace('\n',' '))
print('\nfamily acc')
for f in sorted(set(r['family'] for r in pr)):
    gg=[g for g in gen if byid[g['id']]['family']==f]
    print(f,len(gg),sum(g.get('correct',False) for g in gg)/len(gg),Counter(g.get('failure') for g in gg))
```