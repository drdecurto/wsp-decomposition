```python
# Boundary-view and wrong_facts failures in original
bf=[g for g in G if g['view']=='boundary']
print(collections.Counter(g['failure'] for g in bf))
for g in [g for g in bf if not g['correct']][:4]:
    print(g['family'],g['language'],g['failure'],g['response'][:260].replace('\n',' '));print()
wf=[g for g in G if g['failure']=='wrong_facts' and g['view']!='boundary']
for g in wf[:4]:
    print(g['family'],g['view'],g['response'][:260].replace('\n',' ')); print('GOLD facts',json.loads(byid[g['id']]['gold_response'])['facts']);print()
```