```python
# Build split of group_ids into selection (A) and holdout (B); sample 512 diagnostic prompts from A
import numpy as np, random
rng=np.random.default_rng(0)
g=P.group_id.unique(); rng.shuffle(g)
A=set(g[:len(g)//2]); B=set(g[len(g)//2:])
json.dump({'A':list(map(str,A)),'B':list(map(str,B))},open('split.json','w'))
PA=P[P.group_id.isin(A)&(P.view!='units')]
# stratify: sample per (language, view) ~ 512/(13*8)=~5
S=PA.groupby(['language','view'],group_keys=False).apply(lambda d:d.sample(5,random_state=1))
S=S.sample(512,random_state=2) if len(S)>512 else S
print(len(S), S.family.value_counts().to_dict())
json.dump(list(S.id),open('diag1.json','w'))
```