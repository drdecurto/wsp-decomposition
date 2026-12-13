```python
# Redo without 'units' view (not in the test's 8 views)
B2=B[B.view!='units'].reset_index(drop=True)
B2['k']=B2.groupby(['language','view']).cumcount(); B2=B2.sort_values('k',kind='stable').reset_index(drop=True)
sw=B2.id[:128].tolist(); conf=B2.id[128:640].tolist()
json.dump(sw,open('sweep3_ids.json','w')); json.dump(conf,open('conf_ids.json','w'))
print(B2.iloc[:128].view.value_counts().to_dict(), B2.iloc[128:640].family.value_counts().to_dict())
```