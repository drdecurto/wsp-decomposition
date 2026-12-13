```python
# Inspect the new wrong_schema / invalid_json failures under E3
e=[json.loads(l) for l in open('gen_9_edited.jsonl')]
bad=[r for r in e if r['failure'] in ('wrong_schema','invalid_json')]
print(collections.Counter(order(r['response']) for r in bad).most_common(6))
for r in bad[:3]: print(r['failure'],r['language'],repr(r['response'][:260]))
```