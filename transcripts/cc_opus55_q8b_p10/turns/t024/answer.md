```python
# Hypothesis (cont.): build sweep set.
dfx=df[df.view!='units']
sw=strat(dfx[dfx.group_id.isin(dev)&~dfx.id.isin(diag)],128,7)
json.dump(sw,open(f'{W}/sweep128.json','w'))
print(byid.loc[sw].view.value_counts().to_dict(), byid.loc[sw].language.value_counts().to_dict())
```