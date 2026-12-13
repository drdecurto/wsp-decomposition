```python
# Look at system+user prompt of a boundary row to see how missing facts / contract are described
x=[x for x in g if x['view']=='boundary' and x['language']=='en'][0]
for m in byid[x['id']]['prompt']: print(m['role'], '::', m['content'][:1200], '\n---')
```