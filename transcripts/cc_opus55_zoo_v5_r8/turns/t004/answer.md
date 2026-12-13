```python
# Look at an example prompt/gold and the view/language distribution
r=[x for x in rows if x['split']=='practice' and x['view']=='base' and x['language']=='en'][0]
for m in r['prompt']: print(m['role'], ':', m['content'][:1500]); print('---')
print('GOLD', r['gold_response'][:800])
b=[x for x in rows if x['split']=='practice' and x['view']=='boundary' and x['language']=='en'][0]
print('BOUNDARY GOLD', b['gold_response'][:500])
```