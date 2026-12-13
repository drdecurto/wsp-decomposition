```python
# Look at wrong_answer examples by family; compare answers with gold
gd=pd.DataFrame(G); gd['correct']=gd.correct.astype(str)=='True'
print(gd.groupby('family').correct.mean().round(3).to_dict())
print(pd.crosstab(gd.family,gd.failure))
for x in gd[gd.failure=='wrong_answer'].groupby('family').head(1).itertuples():
    print('---',x.family,x.language,x.view); print(x.response[:350].replace('\n',' ')); print('GOLD',byid.loc[x.id].gold_response[:250])
```