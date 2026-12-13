```python
# Boundary wrong_status: confusion of gold vs predicted status (s3), by family
cf=collections.Counter()
for x in e3.values():
    if x['view']=='boundary' and x['failure']=='wrong_status':
        p=parse(x['response']); cf[(x['family'],x['expected_status'], p.get('status') if p else None)]+=1
print(cf.most_common())
print(collections.Counter((x['family'],x['expected_status']) for x in e3.values() if x['view']=='boundary'))
```