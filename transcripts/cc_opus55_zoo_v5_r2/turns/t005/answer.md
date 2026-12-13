```python
# Split practice groups into dev/holdout; build stratified 512-problem diag set
import numpy as np, random
rng=np.random.default_rng(0)
P=df[df.split=='practice']; T=df[df.split=='transfer_check']
g=P.group_id.unique(); rng.shuffle(g)
dev_g=set(g[:100]); hold_g=set(g[100:])
dev=P[P.group_id.isin(dev_g)&(P.view!='units')]
diag=dev.sample(512,random_state=1)
json.dump(diag.id.tolist(),open('diag1.json','w'))
json.dump({'dev':sorted(map(str,dev_g)),'hold':sorted(map(str,hold_g))},open('split.json','w'))
print(diag.view.value_counts().to_dict(), diag.language.value_counts().to_dict())
open('notes.md','w').write("# Notes\n- cwd is work folder. split.json dev/hold groups. diag1.json = 512 dev ids\n")
```