```python
# Show responses vs gold for wrong_answer cases, plus prompt
for x in [y for y in k if y['failure']=='wrong_answer'][:5]+[y for y in k if y['failure']=='wrong_facts'][:3]:
    r=byid.loc[x['id']]
    print('---',x['failure'], r['family'], r['view'], r['language'])
    print('Q:', r['prompt'][1]['content'][:250].replace('\n',' | '))
    print('OUT:', x['response'][:300]); print('GOLD:', r['gold_response'][:200])
```