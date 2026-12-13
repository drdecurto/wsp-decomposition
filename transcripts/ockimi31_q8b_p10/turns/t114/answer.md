```python
# Analyze generation-time failure mechanisms by family and identify reusable probes for a final causal edit.
base=readgen('gen_1.jsonl')
for fam in sorted(set(r['family'] for r in base)):
    rs=[r for r in base if r['family']==fam]
    print(fam,len(rs),sum(r['correct'] for r in rs),collections.Counter(r['failure'] for r in rs))
print('\nwrong answer excerpts by family')
seen=set()
for r in base:
    if r['failure']=='wrong_answer' and r['family'] not in seen:
        seen.add(r['family']); row=prac[r['id']]
        print('\n',r['family'],r['language'],r['view'],'world',row['world'])
        print('GOLD',row['gold_response'][:260])
        print('OUT',r['response'][:300])
# parse practice languages/families/views and group coverage
print('\npractice n',len(prac),'families',collections.Counter(x['family'] for x in prac.values()),'views',collections.Counter(x['view'] for x in prac.values()))
print('groups',len(set(x['group_id'] for x in prac.values())))
```