```python
# Build 512-item held-out confirmation set from 'conf' half (no 'units' view), stratified over view/family/language
import random
random.seed(7)
C=S[(S.half=='conf')&(S.view!='units')&(~S.id.isin(used))]
print(C.view.value_counts().to_dict(), C.family.value_counts().to_dict())
ids=C.groupby(['view','family'],group_keys=False).apply(lambda d:d.sample(min(len(d),11),random_state=1))
ids=ids.sample(frac=1,random_state=2).id.tolist()
if len(ids)<512: ids+=C[~C.id.isin(ids)].sample(512-len(ids),random_state=3).id.tolist()
ids=ids[:512]; json.dump(ids,open('conf5_ids.json','w'))
print(len(ids), C[C.id.isin(ids)].view.value_counts().to_dict())
```