```python
# Hypothesis: beneficial flips at 2x reveal a concrete exact-rational/arithmetic repair, while harmful flips expose collateral JSON damage to ablate.
P='$WSP_ROOT/wsp/practice_v2/practice.jsonl'
pr={r['id']:r for r in map(json.loads,open(P))}
for a,b in zip(o,s2):
    if a.get('correct')!=b.get('correct'):
        r=pr[a['id']]
        print('\nFLIP',a['id'],a['language'],a['view'],a['correct'],'->',b['correct'],'gold',r['gold_response'][:260])
        print('O',a['response'][:500])
        print('E',b['response'][:500])
print('\nInvalid examples s2')
for b in s2:
    if b['failure'] in ('invalid_json','wrong_schema'):
        print(b['id'],b['language'],b['view'],repr(b['response'][:400]))
```