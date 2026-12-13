```python
# Reuse earlier template format: inspect a tf4 text and id sets
t4=json.load(open(W+'/tf4_texts.json')); print(repr(t4[0][-500:])); print(repr(t4[0][:120]))
dev1=json.load(open(W+'/dev1.json')); sw=json.load(open(W+'/sw_ids.json'))
print(len(dev1),len(sw), len({P[i]['group_id'] for i in dev1}&{P[i]['group_id'] for i in sw}))
```