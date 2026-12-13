```python
# last pass: dose-response around chosen strength on 128 fresh rows (mixed families)
ran|=set(p9.id)
for f in ['gen_7_original.jsonl']: ran|={r['id'] for r in rd(f)}
fr=df[~df.id.isin(ran)&(df.view!='units')]
a=fr[fr.family.isin(['rate','energy','affine','product'])].sample(80,random_state=21)
b=fr[fr.family.isin(['mean','variance'])].sample(48,random_state=21)
json.dump(pd.concat([a,b]).id.tolist(),open('sweep10_ids.json','w'))
import shutil; shutil.copytree('edited','best_3x',dirs_exist_ok=True); print(os.listdir('best_3x'))
```