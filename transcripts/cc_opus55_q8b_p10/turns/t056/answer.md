```python
# trim to 512 (9 views present)
print(collections.Counter(BY[i]['view'] for i in hold512))
random.seed(3); h=hold512[:]; random.shuffle(h); hold512=h[:512]
json.dump(hold512,open(f'{W}/hold512.json','w')); len(hold512)
```