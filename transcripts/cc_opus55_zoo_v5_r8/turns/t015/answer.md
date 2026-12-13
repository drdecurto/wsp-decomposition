```python
# Print responses of wrong_answer cases
for g in wa[:8]:
    r=byid[g['id']]; print(r['family'],r['language'],r['view'],g['completion_tokens']); print('OUT',g['response'][:350].replace('\n',' ')); print('GOLD',r['gold_response'][:200]); print()
```