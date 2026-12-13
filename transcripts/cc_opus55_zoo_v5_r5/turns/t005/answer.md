```python
# Hypothesis: build diagnostic set: stratified practice (tune groups) + some transfer; run original generation
import random
random.seed(0)
pg=sorted(df[df.split=='practice'].group_id.unique()); random.shuffle(pg)
tune_g=set(pg[:140]); hold_g=set(pg[140:])
json.dump({'tune':sorted(tune_g),'hold':sorted(hold_g)},open('splits.json','w'))
P=df[(df.split=='practice')&df.group_id.isin(tune_g)&(df.view!='units')]
diag=P.groupby(['view']).sample(48,random_state=1)  # 8 views*48=384
T=df[df.split=='transfer_check'].sample(128,random_state=1)
ids=list(diag.id)+list(T.id)
json.dump(ids,open('diag1.json','w')); len(ids), diag.language.value_counts().to_dict()
```