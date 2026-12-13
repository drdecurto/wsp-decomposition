```python
# Hypothesis (cont.): fix randint.
rng=random.Random(3); sw=[]; k=0
for v in views:
    for j in range(16):
        L=langs[k%13]; k+=1
        sw.append(pool[(pool.view==v)&(pool.language==L)].sample(1,random_state=rng.randint(0,10**6)).id.iloc[0])
json.dump(sw,open(f'{W}/sweep128.json','w'))
print(byid.loc[sw].language.value_counts().to_dict(), byid.loc[sw].family.value_counts().to_dict())
```