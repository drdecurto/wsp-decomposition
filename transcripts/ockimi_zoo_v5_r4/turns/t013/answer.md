```python
# Prepare a 128-problem development subset for the dose-response sweep, retaining language/view balance.
dev128=dev[:128]
json.dump([r['id'] for r in dev128],open('dev128_ids.json','w'))
print(len(dev128),collections.Counter(r['view'] for r in dev128),collections.Counter(r['language'] for r in dev128))
print(os.path.abspath('dev128_ids.json'))
```