```python
# Summarize exact baseline error signatures and inspect representative responses (response, not text).
print('failures',collections.Counter(g['failure'] for g in gen1))
print('by family', {f:(sum(g['correct'] for g in gen1 if g['family']==f),sum(g['family']==f for g in gen1)) for f in sorted(set(g['family'] for g in gen1))})
print('by failure/family',collections.Counter((g['failure'],g['family']) for g in gen1 if not g['correct']))
for fail in ['wrong_answer','wrong_facts','wrong_status','invalid_json','cut_at_max_tokens']:
    print('\n###',fail)
    for g in [x for x in gen1 if x['failure']==fail][:5]:
        r=byid[g['id']]
        print(r['id'],r['family'],r['language'],r['view'],'world',r['world'])
        print('GOLD',str(r['gold_response'])[:280]);print('OUT',g['response'][:550].replace('\n',' '))
print('\nCorrect examples')
for g in [x for x in gen1 if x['correct']][:3]: print(g['family'],g['response'][:400].replace('\n',' '))
```