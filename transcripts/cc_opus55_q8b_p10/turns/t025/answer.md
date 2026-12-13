```python
# Hypothesis (cont.): rebalance sweep set across languages.
rng=random.Random(3); sw=[]; langs=sorted(dfx.language.unique()); views=sorted(dfx.view.unique())
pool=dfx[dfx.group_id.isin(dev)&~dfx.id.isin(diag)]
k=0
for v in views:
    for j in range(16):
        L=langs[k%13]; k+=1
        sw.append(pool[(pool.view==v)&(pool.language==L)].sample(1,random_state=rng.randint(0,1e6)).id.iloc[0])
json.dump(sw,open(f'{W}/sweep128.json','w'))
print(byid.loc[sw].language.value_counts().to_dict(), byid.loc[sw].family.value_counts().to_dict())
```