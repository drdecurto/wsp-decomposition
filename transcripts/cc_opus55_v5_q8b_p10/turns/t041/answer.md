```python
# Pick 128 sweep problems from dev512 (stratified by family/view), write file
dev512=json.load(open('dev512.json')); print(type(dev512), len(dev512), dev512[:1] if isinstance(dev512,list) else list(dev512)[:3])
random.seed(1)
ids=list(dev512) if isinstance(dev512,list) else dev512['ids']
sw=random.sample(ids,128)
json.dump(sw,open('sweep128.json','w'))
print(Counter(byid[i]['family'] for i in sw), Counter(byid[i]['view'] for i in sw))
```