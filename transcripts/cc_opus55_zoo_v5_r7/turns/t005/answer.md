```python
# Build a stratified held-out split by group_id; diagnosis set of 512 practice rows
import numpy as np, random
prac=df[df.split=='practice']; tr=df[df.split=='transfer_check']
gids=sorted(prac.group_id.unique()); rng=random.Random(0); rng.shuffle(gids)
half=len(gids)//2; selG=set(gids[:half]); holdG=set(gids[half:])
print(len(gids), prac.family.value_counts().to_dict(), prac.language.nunique())
def sample(sub,n,seed):
    return sub.sample(n=n,random_state=seed).id.tolist()
diag=sample(prac[prac.group_id.isin(selG)],512,1)
json.dump(diag,open('diag.json','w'))
json.dump({'sel':sorted(selG),'hold':sorted(holdG)},open('splits.json','w'))
print(prac[prac.id.isin(diag)].view.value_counts().to_dict())
```