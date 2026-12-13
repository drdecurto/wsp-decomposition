```python
# Build group split and a stratified diagnostic sample of 512 practice rows
import numpy as np, random
rng=np.random.default_rng(0)
pr=df[df.split=='practice']
gids=pr.group_id.unique(); rng.shuffle(gids)
dev_g=set(gids[:len(gids)//2]); hold_g=set(gids[len(gids)//2:])
json.dump({'dev':list(map(str,dev_g)),'hold':list(map(str,hold_g))},open('groups.json','w'))
print(len(gids), pr.family.value_counts().to_dict(), pr.language.nunique())
dev=pr[pr.group_id.isin(dev_g)]
samp=dev.groupby(['view']).apply(lambda g:g.sample(min(len(g),57),random_state=1)).reset_index(drop=True)
samp=samp.sample(512,random_state=2) if len(samp)>512 else samp
print(len(samp), samp.view.value_counts().to_dict(), samp.family.value_counts().to_dict())
json.dump(samp.id.tolist(),open('diag1.json','w'))
```