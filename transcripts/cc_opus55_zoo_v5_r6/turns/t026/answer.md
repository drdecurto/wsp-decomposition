```python
# Original boundary failures breakdown, and s4 boundary
bd=[x for x in g1 if x['view']=='boundary']
print(collections.Counter(x['failure'] for x in bd))
def st(r):
    try: return json.loads(r)['status']
    except: return 'parse'
print(collections.Counter(st(x['response']) for x in bd))
for x in [x for x in bd if x['failure']=='wrong_facts'][:2]+[x for x in bd if x['failure']=='wrong_status'][:2]:
    print(x['failure'],'|',x['response'][:250].replace('\n',' '),'| GOLDfacts',json.loads(byid.loc[x['id'],'gold_response'])['facts'])
```