```python
# Build tune/holdout split by group_id; sample 512 diagnostic problems (no 'units' view) stratified
import numpy as np, random
rng=np.random.default_rng(0)
P=df[(df.split=='practice')&(df.view!='units')]
gids=P.group_id.unique(); rng.shuffle(gids)
hold=set(gids[:len(gids)//3]); tune=set(gids[len(gids)//3:])
json.dump({'hold':sorted(map(str,hold)),'tune':sorted(map(str,tune))},open('split.json','w'))
T=P[P.group_id.isin(tune)]
diag=T.groupby(['view','language'],group_keys=False).apply(lambda g:g.sample(5,random_state=1)).sample(512,random_state=2)
json.dump(diag.id.tolist(),open('diag1.json','w'))
print(len(gids), diag.view.value_counts().to_dict(), diag.family.value_counts().to_dict())
```