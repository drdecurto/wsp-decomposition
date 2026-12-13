```python
# Read s1 outputs: what does the model write after the forced first key?
r1=[json.loads(l) for l in open('gen_7_s1.jsonl')]
for x in r1[:4]:
    print(x['failure'], repr(x['response'][:300])); print('---')
print(collections.Counter(x['response'][:30].replace('\n','') for x in r1).most_common(6))
```