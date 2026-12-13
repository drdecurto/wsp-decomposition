```python
# Hypothesis: build dev/holdout split by group_id and a stratified 512-item diagnostic set (no 'units' view).
import random
random.seed(0)
gids=sorted(df.group_id.unique()); random.shuffle(gids)
hold=set(gids[:70]); dev=set(gids[70:])
d=df[(df.view!='units')]
def strat(sub, n, seed):
    rng=random.Random(seed); out=[]
    views=sorted(sub.view.unique()); langs=sorted(sub.language.unique())
    per=n//len(views)
    for v in views:
        s=sub[sub.view==v]
        ids=s.sample(frac=1,random_state=seed).groupby('language').head(10)  # balance langs
        out+=list(ids.sample(n=per,random_state=seed).id)
    return out
diag=strat(d[d.group_id.isin(dev)],512,1)
json.dump(diag,open(f'{W}/diag512.json','w'))
dd=df.set_index('id').loc[diag]
print(dd.view.value_counts().to_dict()); print(dd.language.value_counts().to_dict()); print(dd.family.value_counts().to_dict())
json.dump({'hold':sorted(hold),'dev':sorted(dev)},open(f'{W}/split.json','w'))
open(f'{W}/notes.md','w').write("# Notes\n- split.json: hold (70 groups) / dev groups. diag512.json = stratified dev diag set.\n- Practice families differ from test families (test: journey/production/compound interest) -> aim for generic fixes.\n")
```