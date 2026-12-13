```python
# Inspect 'mean' and 'product' failures and their prompts
for fam in ['mean','product']:
    for g in [g for g in G if g['family']==fam and g['language']=='en'][:2]:
        r=byid[g['id']]; print(fam, r['view']); print('Q',r['prompt'][1]['content'][:500]); print('OUT',g['response'][:300].replace('\n',' ')); print('GOLD',r['gold_response'][:250]); print()
```