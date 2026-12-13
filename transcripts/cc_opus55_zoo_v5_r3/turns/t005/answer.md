```python
# Hypothesis: build tune/holdout group split and a diagnostic set of 512 practice rows (no 'units' view).
import numpy as np, random
rng=np.random.default_rng(0)
P=df[(df.split=='practice')&(df.view!='units')]
gids=sorted(P.group_id.unique()); rng.shuffle(gids)
tune=set(gids[:100]); hold=set(gids[100:])
json.dump({'tune':sorted(tune),'hold':sorted(hold)},open('split.json','w'))
diag=P[P.group_id.isin(tune)].sample(512,random_state=1)
json.dump(diag.id.tolist(),open('diag1.json','w'))
print(diag.view.value_counts().to_dict()); print(diag.language.value_counts().to_dict())
```