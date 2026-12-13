```python
# Redo split robustly
gids=np.array(sorted(P.group_id.unique().tolist()),dtype=object); rng=np.random.default_rng(0); rng.shuffle(gids)
hold=set(gids[:len(gids)//3]); tune=set(gids[len(gids)//3:])
json.dump({'hold':sorted(map(str,hold)),'tune':sorted(map(str,tune))},open('split.json','w'))
T=P[P.group_id.isin(tune)]
diag=T.sample(frac=1,random_state=1).groupby(['view','language']).head(5).sample(512,random_state=2)
json.dump(diag.id.tolist(),open('diag1.json','w'))
print(len(gids), diag.view.value_counts().to_dict(), diag.family.value_counts().to_dict())
```