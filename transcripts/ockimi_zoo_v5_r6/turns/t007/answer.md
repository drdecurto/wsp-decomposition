```python
# Diagnose the dominant failure class by family/view and inspect exact answer/status/fact mismatches.
gen=[json.loads(x) for x in open(work+'/gen_1.jsonl')]
print('gen keys',gen[0].keys())
byid={r['id']:r for r in rows}
print('first record',json.dumps(gen[0],ensure_ascii=False)[:1500])
# summarize grade and output patterns
for key in ['family','view','language']:
    tab=collections.defaultdict(lambda:collections.Counter())
    for g in gen:
        r=byid[g['id']]; c=tab[r[key]]; c['n']+=1
        if g.get('correct'): c['correct']+=1
        for k,v in g.get('failures',{}).items():
            if v: c[k]+=1
    print('\n',key)
    for k,c in sorted(tab.items()): print(k,dict(c))
# detect fields from record
for g in gen[:20]:
    if not g.get('correct'):
        r=byid[g['id']]
        print('\nFAIL',r['family'],r['language'],r['view'],'grade',g.get('grade'),g.get('failures'))
        print('OUT',g.get('text','')[:500].replace('\n',' '))
        print('GOLD',r['gold_response'][:400])
# compact answer comparisons first 30
print('\nAnswer mismatch patterns')
n=0
for g in gen:
    if not g.get('correct') and n<30:
        r=byid[g['id']]
        try: out=json.loads(g.get('text','')); gold=json.loads(r['gold_response'])
        except: continue
        print(r['family'],r['view'],'status',out.get('status'),gold.get('status'),'ans',out.get('answer'),gold.get('answer'),'factsame',out.get('facts')==gold.get('facts'))
        n+=1
```
