```python
# Hypothesis: paired summary of gen_1 tells me baseline accuracy, failure types, and candA effect
import pandas as pd
do=pd.DataFrame(Ro); de=pd.DataFrame(Re)
for d in (do,de): d['ok']=d.correct.astype(str)=='True'
print('orig',do.ok.mean(),'edit',de.ok.mean())
m=do.merge(de,on='id',suffixes=('_o','_e'))
print('w->r',((~m.ok_o)&m.ok_e).sum(),'r->w',(m.ok_o&~m.ok_e).sum())
print(do.failure.value_counts().to_dict()); print(de.failure.value_counts().to_dict())
print(do.groupby('view').ok.mean().round(2).to_dict()); print(de.groupby('view').ok.mean().round(2).to_dict())
print(do.family.value_counts().to_dict())
print(open('dev1.json').read()[:200])
```