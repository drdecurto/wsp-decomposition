```python
# Inspect remaining boundary failures: is status 'solved' despite null facts?
for e in bf[:6]:
    print(e['failure'], e['language'], repr(e['response'][:260])); print('---')
c=collections.Counter()
for e in bf:
    try: c[json.loads(e['response']).get('status')]+=1
    except Exception: c['parse_err']+=1
c
```