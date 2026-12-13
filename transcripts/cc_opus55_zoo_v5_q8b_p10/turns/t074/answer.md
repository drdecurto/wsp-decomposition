```python
# fix sampling: few unused groups left? use ids not used instead
print(c.group_id.nunique(), len(c))
c2=df[df.family.isin(['rate','energy','affine','product'])&~df.id.isin(used)]
print(c2.group_id.nunique())
s=c2.groupby('group_id').sample(1,random_state=7).sample(128,random_state=7)
ids=s.id.tolist(); json.dump(ids,open('sweep7b_ids.json','w')); print(len(ids), s.view.value_counts().to_dict())
```