```python
# Why do remaining boundary items fail (esp. transfer_check)? inspect failure types and excerpts
for s in ['practice','transfer_check']:
    fl=collections.Counter(e['failure'] for e in E if sp[e['id']]['split']==s and e['view']=='boundary' and not e['correct'])
    print(s,fl)
k=0
for e in E:
    if e['view']=='boundary' and not e['correct'] and sp[e['id']]['split']=='transfer_check' and k<4:
        k+=1; r=sp[e['id']]; print('---',e['failure'],json.dumps(r['world'])[:200]); print(e['response'][:300])
```