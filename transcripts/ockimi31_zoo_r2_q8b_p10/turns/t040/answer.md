```python
# Restore the dev128 problem list from the saved paired generation after an accidental truncation.
dev128=[r['id'] for r in map(json.loads,open(work+'/gen_6_original.jsonl'))]
assert len(dev128)==128 and len(set(dev128))==128
json.dump(dev128,open(work+'/panel_dev128.json','w'))
print(len(dev128),dev128[:3])
```