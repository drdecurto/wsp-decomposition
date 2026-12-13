```python
# Deterministic balanced diagnostic sample: each family x view cell gets ~11 rows cycling through languages
langs=sorted(d.language.unique()); rows=[]; k=0
for (f,v),x in dd.groupby(['family','view']):
    for j in range(11):
        L=langs[k%13]; k+=1
        c=x[x.language==L]
        if len(c): rows.append(c.sample(1,random_state=k).iloc[0])
diag=pd.DataFrame(rows).sample(frac=1,random_state=0).iloc[:512]
print(len(diag), diag.language.value_counts().to_dict()); print(diag['view'].value_counts().to_dict())
json.dump(list(diag.id),open('diag_ids.json','w'))
```