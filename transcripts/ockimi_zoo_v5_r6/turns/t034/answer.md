```python
# Compare predictions with gold on representative failures and quantify arithmetic-vs-schema error structure.
basegen=loadgen(WORK+'/gen_1.jsonl'); byid={r['id']:r for r in rows}
shown=0
for r in basegen.values():
    if r['correct'] or shown>=10: continue
    pr=byid[r['id']]
    print('\n',r['family'],r['language'],r['view'],r['failure'])
    print('world',str(pr['world'])[:220])
    print('gold',pr['gold_response'].replace('\n',' ')[:300])
    print('pred',r['response'].replace('\n',' ')[:300])
    shown+=1
# Correctness by family/view/lang and simple response properties
for field in ['family','view','language']:
    print('\n',field)
    for val in sorted(set(r[field] for r in basegen.values())):
        ss=[r for r in basegen.values() if r[field]==val]
        print(val,len(ss),sum(r['correct'] for r in ss),end='; ')
    print()
# gold formatting/length patterns
print('\nGold samples:')
for fam in sorted(set(r['family'] for r in rows if r['split']=='practice')):
    r=next(r for r in rows if r['split']=='practice' and r['family']==fam)
    print(fam,r['gold_response'][:600].replace('\n',' '))
```