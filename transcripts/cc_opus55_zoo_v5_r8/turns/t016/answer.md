```python
# Inspect edited outputs: wrong_schema examples and correct examples
E=[json.loads(l) for l in open('gen_1_edited.jsonl')]
for f in ['wrong_schema','invalid_json']:
    ex=[g for g in E if g['failure']==f][:2]
    for g in ex: print(f, g['language'], g['view']); print(g['response'][:500].replace('\n',' ')); print()
ok=[g for g in E if g['correct']][:2]
for g in ok: print('OK',g['response'][:400].replace('\n',' '))
```