```python
# Language skew check; rebalance the diagnostic sample over family x view x language
print(d.language.value_counts().to_dict())
dd=d[d.half=='dev']
w=1.0/dd.language.map(dd.language.value_counts())
diag=dd.groupby(['family','view'],group_keys=False).apply(lambda x:x.sample(min(len(x),11),weights=w[x.index],random_state=1)).sample(512,random_state=1)
print(diag.language.value_counts().to_dict()); print(diag.view.value_counts().to_dict())
json.dump(list(diag.id),open('diag_ids.json','w'))
```