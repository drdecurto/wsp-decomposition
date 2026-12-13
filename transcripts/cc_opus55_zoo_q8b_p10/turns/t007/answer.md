```python
# Stratified sample with groupby.sample
S=PA.groupby(['language','view']).sample(5,random_state=1)
S=S.sample(512,random_state=2)
print(len(S), S.family.value_counts().to_dict(), S.view.value_counts().to_dict())
json.dump(list(S.id),open('diag1.json','w'))
```