```python
# Build splits: tune families vs pseudo-transfer families; dev/confirm group split; diagnostic sample of 512
import random
rng=random.Random(0)
d=df[df.view!='units'].copy()
groups=sorted(d.group_id.unique()); rng.shuffle(groups)
dev_g=set(groups[:len(groups)//2]); conf_g=set(groups)-dev_g
d['half']=d.group_id.map(lambda g:'dev' if g in dev_g else 'conf')
TUNE_F=['rate','energy','affine','mean']; TRANS_F=['product','variance']
diag=d[d.half=='dev'].groupby(['family','view'],group_keys=False).apply(lambda x:x.sample(min(len(x),11),random_state=0))
diag=diag.sample(512,random_state=0) if len(diag)>512 else diag
print(len(diag), diag.language.value_counts().to_dict())
json.dump(list(diag.id),open('diag_ids.json','w'))
d[['id','group_id','family','view','language','half']].to_csv('splits.csv',index=False)
```